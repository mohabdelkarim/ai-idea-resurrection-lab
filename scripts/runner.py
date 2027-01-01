from __future__ import annotations

import contextlib
import filecmp
import json
import logging
import os
import shutil
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any

from config import MAX_DAILY_RESURRECTIONS, RESURRECTION_BASE_FOLDER

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
LOGGER = logging.getLogger(__name__)

REQUIRED_ENV_VARS = (
    "GITHUB_TOKEN",
    "GROQ_API_KEY",
)


def validate_env() -> None:
    missing: list[str] = []
    for var_name in REQUIRED_ENV_VARS:
        if not os.environ.get(var_name, "").strip():
            missing.append(var_name)
    if not missing:
        return
    for var_name in missing:
        LOGGER.error("Missing required environment variable: %s", var_name)
    sys.exit(1)


def report_outcome(outcome: str) -> None:
    """Tell the workflow how the run ended."""
    LOGGER.info("Run outcome: %s", outcome)
    output = os.environ.get("GITHUB_OUTPUT", "")
    if output:
        with Path(output).open("a", encoding="utf-8") as handle:
            handle.write(f"outcome={outcome}\n")


def count_todays_resurrections() -> int:
    """How many resurrection folders were created for today's calendar date."""
    today = datetime.now().strftime("%Y-%m-%d")
    base = Path(RESURRECTION_BASE_FOLDER)
    if not base.exists():
        return 0
    count = 0
    for child in base.iterdir():
        if child.is_dir() and child.name.startswith(today + "_") and (child / "meta.json").exists():
            count += 1
    return count


def load_generated_meta(folder: str) -> dict[str, Any]:
    return json.loads((Path(folder) / "meta.json").read_text(encoding="utf-8"))


def _analyse() -> Path:
    from analyzer import analyze
    from generator import generate
    from readme_generator import update_readme
    from scanner import mark_repo_used, mark_resurrected, scan_issues
    from score_card import generate_for_resurrection
    from stats import update_stats

    scan_issues()
    path = analyze()
    folder = generate(path)
    meta = load_generated_meta(str(folder))
    mark_resurrected(meta["repo"], meta["issue_number"])
    mark_repo_used(meta["repo"])
    generate_for_resurrection(folder, meta)
    update_stats()
    update_readme()
    return folder


def _promote(root: Path, work: Path, folder: Path | None) -> None:
    """Only replace complete outputs; without a folder, only the graveyard records. Restore the pre-analysis refresh on I/O failure."""
    backup = work / "backup"
    files = [Path("README.md")] if folder else []
    for directory in ("stats", "graveyard") if folder else ("graveyard",):
        files.extend(p.relative_to(work) for p in (work / directory).glob("*.json"))
    replaced = []
    try:
        for relative in files:
            dest = root / relative
            if dest.exists():
                if filecmp.cmp(dest, work / relative, shallow=False):
                    continue
                (backup / relative).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(dest, backup / relative)
            dest.parent.mkdir(parents=True, exist_ok=True)
            (work / relative).replace(dest)
            replaced.append(relative)
        if folder:
            (root / folder).parent.mkdir(parents=True, exist_ok=True)
            (work / folder).rename(root / folder)
    except OSError:
        for relative in reversed(replaced):
            if (backup / relative).exists():
                (backup / relative).replace(root / relative)
            else:
                (root / relative).unlink()
        raise


def run_pipeline() -> str:
    """Return analysed, refreshed, rejected, no_candidate or provider_unavailable."""
    from analyzer import NoPublication, ProviderUnavailable

    if (count_todays_resurrections() >= MAX_DAILY_RESURRECTIONS
            and os.environ.get("ALLOW_EXTRA", "").lower() != "true"):
        LOGGER.info("Daily cap reached, no new publication")
        return "refreshed"
    root = Path.cwd()
    with tempfile.TemporaryDirectory(dir=root, prefix=".lab-") as tmp:
        work = Path(tmp)
        for directory in ("templates", "stats", "graveyard", RESURRECTION_BASE_FOLDER):
            if (root / directory).exists():
                shutil.copytree(root / directory, work / directory)
            else:
                (work / directory).mkdir()
        folder, outcome = None, "analysed"
        with contextlib.chdir(work):
            try:
                folder = _analyse()
            except NoPublication as result:
                outcome = result.outcome
            except ProviderUnavailable as error:
                LOGGER.error("%s", error)
                outcome = "provider_unavailable"
        _promote(root, work, folder)
    return outcome


if __name__ == "__main__":
    from dotenv import dotenv_values
    local = dotenv_values(".env")
    for key in REQUIRED_ENV_VARS:
        if local.get(key):
            os.environ.setdefault(key, local[key])
    validate_env()
    result = run_pipeline()
    report_outcome(result)
    if result == "provider_unavailable":
        sys.exit(1)
