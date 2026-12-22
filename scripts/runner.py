from __future__ import annotations

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Callable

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

CRITICAL_STEPS = {
    "GitHub Issue Scanner",
    "AI Analyzer",
    "File Generator",
}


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


def export_to_github_env(key: str, value: str) -> None:
    env_file = os.environ.get("GITHUB_ENV", "")
    if not env_file:
        return
    safe_value = value.replace("\r", " ").replace("\n", " ").strip()
    path = Path(env_file)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(f"{key}={safe_value}\n")


def run_step(step_name: str, fn: Callable[[], None]) -> bool:
    LOGGER.info("\u25b6 Running: %s", step_name)
    try:
        fn()
    except Exception as error:
        LOGGER.error("\u274c %s failed: %s", step_name, error)
        return False
    LOGGER.info("\u2705 %s completed.", step_name)
    return True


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


def export_commit_vars(meta: dict[str, Any]) -> None:
    export_to_github_env("ISSUE_TITLE", str(meta.get("title", "Unknown")))
    export_to_github_env("ISSUE_REPO", str(meta.get("repo", "unknown/unknown")))
    export_to_github_env("ISSUE_NUMBER", str(meta.get("issue_number", "0")))
    export_to_github_env("ISSUE_URL", str(meta.get("original_url", "")))
    export_to_github_env("IMPACT_SCORE", str(meta.get("impact_score", 0)))


def run_pipeline() -> None:
    _temp_file_path: list[str] = [""]
    _generated_folder: list[str] = [""]
    results: dict[str, bool] = {}

    already_today = count_todays_resurrections()
    extra = os.environ.get("ALLOW_EXTRA", "").lower() == "true"
    if already_today >= MAX_DAILY_RESURRECTIONS and not extra:
        LOGGER.info(
            "[Runner] Daily cap reached (%d/%d). Skipping pipeline.",
            already_today,
            MAX_DAILY_RESURRECTIONS,
        )
        sys.exit(0)

    def _scanner_step() -> None:
        from scanner import scan_issues
        scan_issues()

    def _analyzer_step() -> None:
        from analyzer import analyze
        path = analyze()
        if not path:
            raise RuntimeError(
                "Analyzer returned no temp file path — "
                "no unresurrected issues found or all repos are in cooldown."
            )
        _temp_file_path[0] = path
        LOGGER.info("[Runner] Analyzer wrote temp file: %s", path)

    def _generator_step() -> None:
        from generator import generate
        from scanner import mark_repo_used, mark_resurrected

        path = _temp_file_path[0]
        if not path:
            raise RuntimeError(
                "Generator called but no temp file path is set. "
                "Analyzer step may have been skipped or failed."
            )
        try:
            temp_data = json.loads(Path(path).read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as error:
            raise RuntimeError(f"Cannot read analyzer temp file {path}: {error}") from error

        issue = temp_data.get("issue", {})
        folder = generate(temp_file_path=path)
        _generated_folder[0] = str(folder)

        if not (folder / "meta.json").exists():
            raise RuntimeError(f"Generator claimed success but meta.json missing at {folder}")

        if isinstance(issue, dict):
            repo = str(issue.get("repo", ""))
            issue_number = int(issue.get("issue_number", 0))
            if repo and issue_number:
                mark_resurrected(repo, issue_number)
                mark_repo_used(repo)

    def _score_card_step() -> None:
        from score_card import generate_for_resurrection
        generate_for_resurrection(Path(_generated_folder[0]), load_generated_meta(_generated_folder[0]))

    def _stats_step() -> None:
        from stats import update_stats
        update_stats()

    def _readme_step() -> None:
        from readme_generator import update_readme
        update_readme()

    steps = [
        ("GitHub Issue Scanner", _scanner_step),
        ("AI Analyzer",          _analyzer_step),
        ("File Generator",       _generator_step),
        ("Score Card Generator", _score_card_step),
        ("Stats Engine",         _stats_step),
        ("README Generator",     _readme_step),
    ]

    for step_name, step_fn in steps:
        ok = run_step(step_name, step_fn)
        results[step_name] = ok
        if not ok and step_name in CRITICAL_STEPS:
            LOGGER.error(
                "\u274c Critical step '%s' failed — aborting pipeline.", step_name
            )
            sys.exit(1)

    meta = load_generated_meta(_generated_folder[0])
    export_commit_vars(meta)

    critical_ok = all(results.get(s, False) for s in CRITICAL_STEPS)
    non_critical_failures = [
        name for name, ok in results.items()
        if not ok and name not in CRITICAL_STEPS
    ]
    if non_critical_failures:
        LOGGER.warning(
            "[Runner] Non-critical steps failed (pipeline still succeeds): %s",
            ", ".join(non_critical_failures),
        )

    total = len(results)
    passed = sum(results.values())
    LOGGER.info("Pipeline complete. Steps: %d/%d passed.", passed, total)

    if not critical_ok:
        sys.exit(1)


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    validate_env()
    run_pipeline()
