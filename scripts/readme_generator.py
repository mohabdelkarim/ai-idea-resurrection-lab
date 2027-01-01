from __future__ import annotations

import logging
import re
import sys
from pathlib import Path
from typing import Any

from config import REPO_URL, REPOS_TO_SCAN, SITE_URL, STATS_FILE


logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
LOGGER = logging.getLogger(__name__)


def _sanitize(text: Any) -> str:
    """UTF-8 clean + escape markdown pipe characters to prevent table breakage."""
    s = str(text) if not isinstance(text, str) else text
    s = s.encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")
    # Escape pipe chars that would break Markdown table rows
    s = s.replace("|", "\\|")
    return s


def _deep_sanitize(value: Any) -> Any:
    if isinstance(value, str):
        return value.encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")
    if isinstance(value, dict):
        return {k: _deep_sanitize(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_deep_sanitize(item) for item in value]
    return value


# ---------------------------------------------------------------------------
# README template — {{ and }} are literal braces; {name} are format slots
# ---------------------------------------------------------------------------

README_TEMPLATE = """\
# AI Idea Resurrection Lab

[![CI]({repo_url}/actions/workflows/ci.yml/badge.svg)]({repo_url}/actions/workflows/ci.yml)

Find a long-quiet GitHub request, see what has already changed, and decide whether to build a small experiment. A weekly workflow rechecks upstream status. New analyses are started by hand and read by a person before they are merged.

**[Browse the register]({site_url})** · [Run offline](#run-it-yourself) · [Workflow history]({repo_url}/actions/workflows/daily-resurrection.yml)

{latest}

{top}

## Numbers

{stats}

## Quick tour

Read the [passive event listeners analysis](resurrections/2026-12-22_react-react_6436/analysis.md), then compare the proposed behavior with the original thread.

<details>
<summary>Preview AI Idea Resurrection Lab</summary>

![AI Idea Resurrection Lab interface](.github/tour.jpg)

</details>

To follow new software releases alongside long-running requests, read [NexusFeed](https://github.com/mohabdelkarim/NexusFeed).

## How it works

1. **Scan.** Search {repo_count} well-known repositories for open issues with 20+ positive reactions and no activity for 12 months.
2. **Re-check.** Read a fresh issue snapshot before triage. Check status, activity and positive reactions again.
3. **Collect sources.** The issue, a sample of popular, recent and project-member comments from the first and last pages, merged pull requests that mention it, the repository facts and the dependency files.
4. **Triage.** Drop requests that were already delivered, declined or are not a concrete feature.
5. **Write.** An LLM (gpt-oss-120b on Groq) drafts the analysis from those sources only.
6. **Verify.** Require distinct quotes that match the cited text after normalizing case, whitespace, punctuation and Markdown. Flag recognized technologies and versions absent from the source bundle. A second model call then reviews the draft for unsupported claims.
7. **Check optional code.** Ideas that fit in one dependency-free file get a proof of concept, published only if it passes a syntax or compile check. It is never run.

The **historical interest score** weights positive reactions at 60%, comments at 20% and repository stars at 20%, each on a log scale ([scoring.py](scripts/scoring.py)).

**Limits.** Quote checks prove that a source says something, not that the conclusion drawn from it is right. Designs and hour estimates are model output. Past attention cannot establish current demand. Check the latest release and maintainer decisions before contributing.

## The archive

{archive}

## Run it yourself

```bash
python -m pip install -r requirements.txt
python scripts/demo.py    # open _demo/index.html
pytest -q
ruff check scripts tests
python scripts/site_generator.py --out _site
```

The demo replays a synthetic issue and fixed model responses without credentials or network access after installation. Use Python 3.12. To run live, copy `.env.example` to `.env`, set the two keys, and run `python scripts/runner.py`. This modifies local publication files and consumes provider quota.

PoC checks use `tsc`, `go` and `rustc` when installed. See [CONTRIBUTING.md](CONTRIBUTING.md) for the pipeline rules.

---

## Engineering notes

The first audit found a selection error and unsupported claims. The current pipeline separates legacy data, checks fresh issue snapshots and preserves the previous refresh when analysis fails. See the [pilot decisions](docs/pilot.md) and [report a correction]({repo_url}/issues/new?template=correction.yml).

## Author

Built by [Mo Abdelkarim](https://github.com/mohabdelkarim), software engineer ([LinkedIn](https://www.linkedin.com/in/mohamed-abdelkarim-56771b316/)). I also write [AI Tool Drop](https://mohaabdelkarim.gumroad.com/l/ai-tool-drop), a free weekly newsletter that tests one AI tool per issue.

{footer}

## Scheduled runs

The scheduled workflows run only in this repository. They commit under my account with a `PUSH_TOKEN` secret, and nothing is pushed if the token is missing or belongs to someone else.

To use them in a fork, put your own repository, login and name in the `if:` lines of the workflows and in `.github/owner-git.sh`. Then add a `PUSH_TOKEN` that can write to the repository and read your email addresses.
"""


# ---------------------------------------------------------------------------
# Section builders
# ---------------------------------------------------------------------------

def _entry_link(entry: dict[str, Any]) -> str:
    title = _sanitize(entry["title"]).replace("[", "\\[").replace("]", "\\]")
    return f"[{title}]({SITE_URL}cases/{entry['resurrection_slug']}/)"


def build_latest_section(progress: dict[str, Any]) -> str:
    entry = progress.get("latest")
    if not entry:
        return "## Latest\n\nNo checked requests are currently open."
    return (
        f"## Latest\n\n### {_entry_link(entry)}\n\n"
        f"`{entry['repo']}`, historical interest {entry['impact_score']}/10, {entry['date']}. "
        f"[Original issue]({entry['original_url']})\n\n{_sanitize(entry['one_line_why'])}"
    )


def build_top_section(progress: dict[str, Any]) -> str:
    entries = progress.get("top_demand") or []
    if len(entries) < 2:
        return ""
    rows = [f"| {_entry_link(e)} | `{e['repo']}` | {e['impact_score']}/10 |" for e in entries]
    return "\n".join(["## Highest historical interest among open requests", "", "| Idea | Repo | Interest |", "|---|---|:---:|", *rows])


def build_stats_section(progress: dict[str, Any]) -> str:
    return (
        "| Sourced analyses | Still open upstream | Repos | Checked PoCs | Archive |\n"
        "|:---:|:---:|:---:|:---:|:---:|\n"
        f"| {progress['sourced_total']} | {progress['sourced_still_open']} | {progress['sourced_repos']} "
        f"| {progress['sourced_with_poc']} | {progress['archive_total']} |"
    )


def build_archive_section(progress: dict[str, Any]) -> str:
    upstream = progress["archive_upstream"]
    return (
        f"The first {progress['archive_total']} write-ups (May to December 2026) came from an earlier version "
        "of this pipeline. An audit in December 2026 found that it scanned *closed* issues and let the model "
        "write from memory, so many of its ideas were not abandoned and some claims are wrong.\n\n"
        f"- {upstream['completed']} were closed upstream as completed, "
        f"{progress['archive_fixed_by_change']} of them by a linked commit or merged PR\n"
        f"- {upstream['not_planned']} were closed as not planned\n"
        f"- {progress['archive_poc_valid']} of {progress['archive_poc_total']} PoC files passed their last recorded syntax or compile check\n\n"
        "They stay online with a warning and their real upstream status, and count toward nothing above."
    )


def build_footer_section(progress: dict[str, Any]) -> str:
    return (
        f"This file is generated. Last updated {progress['last_updated']}. "
        "Released under the [MIT License](LICENSE)."
    )


# ---------------------------------------------------------------------------
# Main generator
# ---------------------------------------------------------------------------

def generate_readme(progress: dict[str, Any]) -> str:
    """Generate the full README string from progress data."""
    progress = _deep_sanitize(progress)

    # Plain replacement: str.format() would trip over braces inside issue titles.
    sections = {
        "repo_url": REPO_URL,
        "site_url": SITE_URL,
        "repo_count": str(len(REPOS_TO_SCAN)),
        "latest": build_latest_section(progress),
        "top": build_top_section(progress),
        "stats": build_stats_section(progress),
        "archive": build_archive_section(progress),
        "footer": build_footer_section(progress),
    }

    content = README_TEMPLATE
    for key, value in sections.items():
        content = content.replace("{" + key + "}", value)

    return re.sub(r"\n{3,}", "\n\n", content).rstrip() + "\n"


def update_readme() -> None:
    try:
        from scripts.stats import load_progress
    except ImportError:
        script_dir = Path(__file__).parent
        sys.path.insert(0, str(script_dir))
        from stats import load_progress

    progress = load_progress()
    readme_content = generate_readme(progress)
    repo_root = Path(STATS_FILE).parent.parent
    readme_path = repo_root / "README.md"
    safe_content = readme_content.encode("utf-8", errors="ignore").decode("utf-8")
    readme_path.write_text(safe_content, encoding="utf-8")
    LOGGER.info("README.md updated successfully")
