from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from config import RESURRECTION_BASE_FOLDER, STATS_FILE


logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
LOGGER = logging.getLogger(__name__)


def _sanitize(value: Any) -> Any:
    """Recursively strip surrogate characters from all strings in a structure."""
    if isinstance(value, str):
        return value.encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")
    if isinstance(value, dict):
        return {k: _sanitize(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_sanitize(item) for item in value]
    return value


def _default_progress() -> dict[str, Any]:
    return {
        "last_updated": "",
        "sourced_total": 0,
        "sourced_still_open": 0,
        "sourced_repos": 0,
        "sourced_with_poc": 0,
        "archive_total": 0,
        "archive_upstream": {"open": 0, "completed": 0, "not_planned": 0, "other": 0},
        "archive_fixed_by_change": 0,
        "archive_poc_total": 0,
        "archive_poc_valid": 0,
        "top_demand": [],
        "latest": None,
    }


def load_progress() -> dict[str, Any]:
    path = Path(STATS_FILE)
    if not path.exists():
        LOGGER.warning("Progress file not found: %s. Using defaults.", path)
        return _default_progress()

    try:
        raw = path.read_text(encoding="utf-8", errors="ignore")
        data = json.loads(raw)
    except (ValueError, OSError) as error:
        LOGGER.warning("Invalid progress file %s (%s). Using defaults.", path, error)
        return _default_progress()

    if not isinstance(data, dict):
        LOGGER.warning("Progress file %s is not an object. Using defaults.", path)
        return _default_progress()

    default = _default_progress()
    default.update({key: value for key, value in data.items() if key in default})
    return _sanitize(default)


def save_progress(data: dict[str, Any]) -> None:
    path = Path(STATS_FILE)
    path.parent.mkdir(parents=True, exist_ok=True)
    safe_data = _sanitize(data)
    path.write_text(json.dumps(safe_data, indent=2, ensure_ascii=True), encoding="utf-8")
    LOGGER.info("Written: %s", path)


def load_all_metas() -> list[dict[str, Any]]:
    base = Path(RESURRECTION_BASE_FOLDER)
    if not base.exists():
        LOGGER.warning("Resurrection base folder not found: %s", base)
        return []

    metas: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, int]] = set()  # deduplicate by (repo, issue_number)

    # Sort folders by name descending so the NEWEST folder wins on dedup
    for child in sorted(base.iterdir(), reverse=True):
        if not child.is_dir():
            continue

        meta_path = child / "meta.json"
        if not meta_path.exists():
            raise ValueError(f"Missing {meta_path}")

        try:
            raw = meta_path.read_text(encoding="utf-8")
            parsed = _sanitize(json.loads(raw))
        except (ValueError, OSError) as error:
            raise ValueError(f"Invalid {meta_path}") from error
        if not isinstance(parsed, dict) or not all(parsed.get(k) for k in (
            "repo", "issue_number", "title", "date", "original_url",
        )):
            raise ValueError(f"Incomplete {meta_path}")
        if is_sourced(parsed) and (
            len(parsed.get("evidence") or []) < 2 or not parsed.get("discussion")
        ):
            raise ValueError(f"Missing evidence or discussion in {meta_path}")
        if not (child / "analysis.md").is_file():
            raise ValueError(f"Missing analysis in {child}")

        # Deduplicate: if same (repo, issue_number) was saved twice, keep only the newest
        repo = str(parsed.get("repo", ""))
        issue_number = int(parsed.get("issue_number", 0))
        key = (repo, issue_number)
        if key in seen_keys:
            LOGGER.info("Dedup: skipping older duplicate for %s#%d", repo, issue_number)
            continue
        seen_keys.add(key)
        parsed.setdefault("resurrection_slug", child.name)
        metas.append(parsed)

    # Sort ascending by date for hall-of-fame / chronological display
    metas.sort(key=lambda item: str(item.get("date", "")))
    LOGGER.info("Loaded %d unique resurrection meta files.", len(metas))
    return metas


def is_sourced(meta: dict[str, Any]) -> bool:
    """True for analyses made from an open issue with verified quotes."""
    return meta.get("evidence_level", "verified" if meta.get("pipeline_version") == 2 else "unchecked") == "verified"


def _summary(meta: dict[str, Any]) -> dict[str, Any]:
    keys = ("date", "repo", "issue_number", "title", "impact_score", "one_line_why", "original_url", "resurrection_slug")
    return {key: meta.get(key, "") for key in keys}


def compute_progress(metas: list[dict[str, Any]], now: datetime) -> dict[str, Any]:
    """Aggregate metas (oldest first). Archived analyses never mix with sourced ones."""
    sourced = [m for m in metas if is_sourced(m)]
    archive = [m for m in metas if not is_sourced(m)]
    still_open = [m for m in sourced if (m.get("upstream") or {}).get("state") == "open" and not m.get("refresh_failed")]

    upstream = {"open": 0, "completed": 0, "not_planned": 0, "other": 0}
    for meta in archive:
        status = meta.get("upstream") or {}
        key = "open" if status.get("state") == "open" else status.get("reason", "")
        upstream[key if key in upstream else "other"] += 1

    archive_pocs = [m for m in archive if m.get("has_poc")]
    top = sorted(still_open, key=lambda m: (-int(m.get("impact_score", 0)), -int(m.get("reactions", 0))))[:5]
    return {
        "last_updated": now.strftime("%Y-%m-%d"),
        "sourced_total": len(sourced),
        "sourced_still_open": len(still_open),
        "sourced_repos": len({m.get("repo") for m in sourced}),
        "sourced_with_poc": sum(bool(m.get("poc_validated")) for m in sourced),
        "archive_total": len(archive),
        "archive_upstream": upstream,
        "archive_fixed_by_change": sum(bool((m.get("upstream") or {}).get("fixed_by")) for m in archive),
        "archive_poc_total": len(archive_pocs),
        "archive_poc_valid": sum(bool(m.get("poc_validated")) for m in archive_pocs),
        "top_demand": [_summary(m) for m in top],
        "latest": _summary(still_open[-1]) if still_open else None,
    }


def update_stats() -> dict[str, Any]:
    progress = compute_progress(load_all_metas(), datetime.now(timezone.utc))
    save_progress(progress)
    return progress
