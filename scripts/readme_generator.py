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
[![Weekly run]({repo_url}/actions/workflows/daily-resurrection.yml/badge.svg)]({repo_url}/actions/workflows/daily-resurrection.yml)

Popular feature requests that are still open on GitHub and that nobody has touched for a year. Each week the lab picks one, reads the thread and the project's dependencies, and publishes a write-up with its sources.

**[Browse the register]({site_url})**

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

1. **Scan.** Search {repo_count} well-known repositories for open issues with 20+ reactions and no activity for 12 months.
2. **Re-check.** Ask GitHub whether the issue is still open right before the analysis.
3. **Collect sources.** The issue, its most supported and latest comments, merged pull requests that mention it, the repository facts and the dependency files.
4. **Triage.** Drop requests that were already delivered, declined or are not a concrete feature.
5. **Write.** An LLM (gpt-oss-120b on Groq) drafts the analysis from those sources only.
6. **Verify.** Code, not the model, checks the draft. Quotes must appear word for word in the cited source, and known technologies or version numbers that no source mentions cause a rejection. A second model call then reviews the draft for unsupported claims.
7. **Compile.** Ideas that fit in one dependency-free file get a proof of concept, published only if it passes a syntax or compile check. It is never run.

The **demand score** is arithmetic, not opinion: reactions 60%, comments 20%, stars 20%, each on a log scale ([scoring.py](scripts/scoring.py)).

**Limits.** Quote checks prove that a source says something, not that the conclusion drawn from it is right. Designs and hour estimates are model output. Treat a write-up as a starting point for reading the thread.

## The archive

{archive}

## Run it yourself

```bash
cp .env.example .env    # set GITHUB_TOKEN and GROQ_API_KEY
pip install -r requirements.txt
python scripts/runner.py
```

```bash
pytest -q
ruff check scripts tests
python scripts/site_generator.py --out _site
```

PoC checks use `tsc`, `go` and `rustc` when installed. See [CONTRIBUTING.md](CONTRIBUTING.md) for the pipeline rules.

---

## Author

Built by [Mo Abdelkarim](https://github.com/mohabdelkarim), software engineer ([LinkedIn](https://www.linkedin.com/in/mohamed-abdelkarim-56771b316/)). I also write [AI Tool Drop](https://mohaabdelkarim.gumroad.com/l/ai-tool-drop), a free weekly newsletter that tests one AI tool per issue.

{footer}

## Scheduled publishing

Scheduled Git writes require the repository secret `PUSH_TOKEN`. The workflow checks the account, primary verified email, remote and branch before publishing through the GitHub CLI. A missing or mismatched credential stops publication. Checkout credentials are never reused for pushes.

For a fork, review the repository and owner checks in the workflow and `.github/owner-git.sh` before enabling scheduled writes. Use a token limited to the intended repository with Contents read/write and Email addresses read. Grant issue or pull request permissions only if you use those features.
"""


# ---------------------------------------------------------------------------
# Section builders
# ---------------------------------------------------------------------------

def _entry_link(entry: dict[str, Any]) -> str:
    title = _sanitize(entry["title"]).replace("[", "\\[").replace("]", "\\]")
    return f"[{title}](resurrections/{entry['resurrection_slug']}/analysis.md)"


def build_latest_section(progress: dict[str, Any]) -> str:
    entry = progress.get("latest")
    if not entry:
        return "## Latest\n\nThe first sourced analysis is on its way."
    return (
        f"## Latest\n\n### {_entry_link(entry)}\n\n"
        f"`{entry['repo']}`, demand {entry['impact_score']}/10, {entry['date']}. "
        f"[Original issue]({entry['original_url']})\n\n{_sanitize(entry['one_line_why'])}"
    )


def build_top_section(progress: dict[str, Any]) -> str:
    entries = progress.get("top_demand") or []
    if len(entries) < 2:
        return ""
    rows = [f"| {_entry_link(e)} | `{e['repo']}` | {e['impact_score']}/10 |" for e in entries]
    return "\n".join(["## Most wanted, still open", "", "| Idea | Repo | Demand |", "|---|---|:---:|", *rows])


def build_stats_section(progress: dict[str, Any]) -> str:
    return (
        "| Sourced analyses | Still open upstream | Repos | Compiled PoCs | Archive |\n"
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
        f"- {progress['archive_poc_valid']} of {progress['archive_poc_total']} PoC files pass today's syntax or compile check\n\n"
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
