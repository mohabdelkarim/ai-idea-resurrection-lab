"""Keep published analyses honest.

Refreshes the live upstream status of every analysis, re-checks archived PoCs
with the current validator, puts a status banner on analyses that need one and
retires queued issues that were closed upstream. Safe to run repeatedly.
"""
from __future__ import annotations

import json
import logging
import os
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from config import GRAVEYARD_FOLDER, RESURRECTION_BASE_FOLDER
from poc_validator import normalize_code, validate_poc_code
from stats import is_sourced
from score_card import generate_for_resurrection
from upstream import describe, fetch_statuses

LOGGER = logging.getLogger(__name__)
POC_CHECK_VERSION = 3
_BANNER = re.compile(r"<!-- STATUS -->.*?<!-- /STATUS -->\n\n", re.DOTALL)


def build_banner(meta: dict[str, Any]) -> str:
    """Return the status banner, or an empty string for a sourced, open analysis."""
    status = meta.get("upstream") or {}
    if is_sourced(meta) and status.get("state") == "open" and not meta.get("refresh_failed"):
        return ""
    closed_on = f" on {status['closed_at'][:10]}" if status.get("closed_at") else ""
    fix = f" by [this change]({status['fixed_by']})" if status.get("fixed_by") else ""
    lines = [f"**Upstream status:** [{describe(status)}]({meta.get('original_url', '')}){closed_on}{fix}."]
    if meta.get("refresh_failed"):
        last = str(meta.get("checked_at") or "unknown")[:10]
        lines.insert(0, f"**Refresh failed.** Last successful check: {last}. Status below may be outdated.")
    if not is_sourced(meta):
        lines.append(
            "**Archived.** Written by an LLM from memory, without source checks. "
            "Claims, versions, scores and designs below may be wrong."
        )
        if meta.get("has_poc") and not meta.get("poc_validated"):
            lines.append("The proof of concept does not pass a syntax or standalone compile check.")
    body = "\n>\n".join(f"> {line}" for line in lines)
    return f"<!-- STATUS -->\n> [!WARNING]\n{body}\n<!-- /STATUS -->\n\n"


def _check_poc(folder: Path, meta: dict[str, Any]) -> None:
    if not meta.get("has_poc") or meta.get("poc_check_version") == POC_CHECK_VERSION:
        return
    files = [p for p in sorted((folder / "poc").glob("*")) if p.suffix in {".py", ".ts", ".js", ".go", ".rs"}]
    if not files:
        return
    language = {".py": "python", ".ts": "typescript", ".js": "javascript", ".go": "go", ".rs": "rust"}[files[0].suffix]
    original = files[0].read_text(encoding="utf-8", errors="replace")
    code = normalize_code(original)
    if len(code.splitlines()) > len(original.splitlines()) + 3:
        files[0].write_text(code, encoding="utf-8", newline="\n")
    result = validate_poc_code(code, language)
    meta["poc_check"] = result.status
    if result.skipped:
        return
    meta["poc_validated"] = result.ok
    meta["poc_validation_error"] = result.error[:500]
    meta["poc_check_version"] = POC_CHECK_VERSION


def audit_resurrections(token: str) -> None:
    folders = [p.parent for p in sorted(Path(RESURRECTION_BASE_FOLDER).glob("*/meta.json"))]
    metas = {f: json.loads((f / "meta.json").read_text(encoding="utf-8")) for f in folders}
    statuses = fetch_statuses(((m["repo"], int(m["issue_number"])) for m in metas.values()), token)
    if metas and not statuses:
        raise RuntimeError("Upstream status lookup failed for every analysis")

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(_check_poc, metas.keys(), metas.values()))

    for folder, meta in metas.items():
        # A failed lookup keeps the last known status.
        status = statuses.get((meta["repo"], int(meta["issue_number"])))
        if status:
            meta["upstream"] = status
            meta["checked_at"] = datetime.now(timezone.utc).isoformat()
        meta["refresh_failed"] = not bool(status)
        meta.setdefault("evidence_level", "verified" if is_sourced(meta) else "unchecked")
        meta.setdefault("pipeline_version", 1)
        (folder / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=True), encoding="utf-8", newline="\n")

        if is_sourced(meta):
            generate_for_resurrection(folder, meta)
        page = folder / "analysis.md"
        if page.exists():
            text = _BANNER.sub("", page.read_text(encoding="utf-8"))
            page.write_text(build_banner(meta) + text, encoding="utf-8", newline="\n")
    LOGGER.info("[Archive] Audited %d analyses (%d statuses refreshed).", len(metas), len(statuses))


def _is_pending(issue: dict[str, Any]) -> bool:
    return not issue.get("already_resurrected") and not issue.get("quality_rejected")


def retire_closed_candidates(token: str) -> None:
    queues = {p: json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(GRAVEYARD_FOLDER).glob("*.json"))}
    pending = [issue for issues in queues.values() for issue in issues if _is_pending(issue)]
    statuses = fetch_statuses(((i["repo"], int(i["issue_number"])) for i in pending), token)

    for path, issues in queues.items():
        retired = 0
        for issue in filter(_is_pending, issues):
            status = statuses.get((issue["repo"], int(issue["issue_number"])))
            if status and status["state"] == "closed":
                issue["quality_rejected"] = True
                issue["quality_rejection_reason"] = f"upstream {describe(status)}"
                retired += 1
        if retired:
            path.write_text(json.dumps(issues, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
            LOGGER.info("[Archive] %s: retired %d closed candidate(s).", path.stem, retired)


def main() -> None:
    from readme_generator import update_readme
    from stats import update_stats

    logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    token = os.environ["GITHUB_TOKEN"]
    audit_resurrections(token)
    retire_closed_candidates(token)
    update_stats()
    update_readme()


if __name__ == "__main__":
    main()
