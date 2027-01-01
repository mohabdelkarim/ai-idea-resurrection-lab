from __future__ import annotations

import calendar
import json
import logging
import os
import re
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import requests

from config import (
    GRAVEYARD_FOLDER,
    MAX_ISSUES_PER_REPO,
    MIN_QUALITY_BODY_CHARS,
    MIN_UPVOTES,
    MONTHS_STALE_THRESHOLD,
    REPO_ROTATION_COOLDOWN_DAYS,
    REPOS_TO_SCAN,
    STATS_FOLDER,
)


logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
LOGGER = logging.getLogger(__name__)
MAX_BODY_LENGTH = 3000
SECONDS_BETWEEN_REPOS = 2
# File that tracks last-used date per repo slug
REPO_ROTATION_FILE = Path(STATS_FOLDER) / "repo_rotation.json"

_LOW_QUALITY_TITLE_PATTERNS = [
    re.compile(pattern, re.IGNORECASE) for pattern in [
        r"^\s*[A-Za-z0-9_.:/-]+\s+is\s+(?:beautiful|awesome|amazing|great|cool|nice)\s*!?\s*$",
        r"^\s*(?:lol|lmao|haha|pls|please)\b",
        r"\b(?:meme|troll|joke)\b",
    ]
]

# ---------------------------------------------------------------------------
# Off-topic issue detection
#
# These patterns match the body of issues that are bug reports, Q&A questions,
# or support requests — never candidates for resurrection as ideas/features.
#
# Rules:
#   - Match only against the FIRST ~200 characters of the body (the header line).
#     This avoids false-positives from incidental text deeper in the body.
#   - Keep patterns anchored to well-known issue templates used by major OSS repos.
#   - Do NOT match "🚀 Feature request" or "🌟 New model addition" — those are wanted.
# ---------------------------------------------------------------------------
_OFF_TOPIC_BODY_PREFIXES = re.compile(
    r"""
    ^\s*(?:
        \#{1,3}\s*🐛       |   # "# 🐛 Bug" template header
        \#{1,3}\s*Bug\b    |   # "# Bug" (no emoji variant)
        \#{1,3}\s*❓        |   # "# ❓ Questions & Help"
        \#{1,3}\s*Questions?\s*[&/]?\s*Help  |
        \#{1,3}\s*Support\s+Request |
        \#{1,3}\s*Help\s+(?:Request|Wanted)\b
    )
    """,
    re.IGNORECASE | re.VERBOSE,
)


def _is_off_topic_issue(issue: dict[str, Any]) -> bool:
    """Return True if the issue body looks like a bug report or Q&A question.

    These are support/debugging threads that have no value as resurrection
    candidates regardless of how many upvotes they collected.

    Only inspects the first 200 characters of the body so we avoid false
    positives from incidental bug-report language deeper in a feature request.
    """
    body = str(issue.get("body") or "")
    excerpt = body[:200]
    if _OFF_TOPIC_BODY_PREFIXES.search(excerpt):
        LOGGER.debug(
            "[OffTopic] #%s: body starts with bug/Q&A header — skipping.",
            issue.get("number"),
        )
        return True
    return False


# ---------------------------------------------------------------------------
# Repo rotation helpers
# ---------------------------------------------------------------------------

def _load_rotation() -> dict[str, str]:
    """Load {repo_slug: last_used_date_iso} from disk."""
    if not REPO_ROTATION_FILE.exists():
        return {}
    try:
        data = json.loads(REPO_ROTATION_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}


def _save_rotation(rotation: dict[str, str]) -> None:
    REPO_ROTATION_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPO_ROTATION_FILE.write_text(
        json.dumps(rotation, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def _days_since_iso(date_iso: str) -> float:
    try:
        dt = datetime.fromisoformat(date_iso)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - dt).total_seconds() / 86400
    except ValueError:
        return float("inf")


def is_repo_on_cooldown(repo: str, rotation: dict[str, str]) -> bool:
    """Return True if this repo was used too recently."""
    last_used = rotation.get(repo)
    if not last_used:
        return False
    days = _days_since_iso(last_used)
    on_cooldown = days < REPO_ROTATION_COOLDOWN_DAYS
    if on_cooldown:
        LOGGER.info(
            "[Rotation] Skipping %s — used %.1f days ago (cooldown=%d days).",
            repo, days, REPO_ROTATION_COOLDOWN_DAYS,
        )
    return on_cooldown


def mark_repo_used(repo: str) -> None:
    """Record today as the last-used date for this repo."""
    rotation = _load_rotation()
    rotation[repo] = datetime.now(timezone.utc).isoformat()
    _save_rotation(rotation)
    LOGGER.info("[Rotation] Marked %s as used today.", repo)


# ---------------------------------------------------------------------------
# Graveyard helpers
# ---------------------------------------------------------------------------

@dataclass(slots=True)
class GraveyardEntry:
    repo: str
    issue_number: int
    title: str
    body: str
    reactions: int
    created_at: str
    updated_at: str
    labels: list[str]
    url: str
    html_url: str
    author_login: str
    author_profile: str
    comments: int = 0
    state: str = "open"
    state_reason: str = ""
    closed_at: str = ""
    already_resurrected: bool = False
    quality_rejected: bool = False
    quality_rejection_reason: str = ""


def stale_cutoff(now: datetime | None = None) -> datetime:
    today = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    year, month = divmod(today.year * 12 + today.month - 1 - MONTHS_STALE_THRESHOLD, 12)
    return today.replace(year=year, month=month + 1, day=min(today.day, calendar.monthrange(year, month + 1)[1]))


def _sanitize_repo_name(repo: str) -> str:
    return repo.replace("/", "__")


def _graveyard_path(repo: str) -> Path:
    return Path(GRAVEYARD_FOLDER) / f"{_sanitize_repo_name(repo)}.json"


def load_graveyard(repo: str) -> list[dict[str, Any]]:
    path = _graveyard_path(repo)
    if not path.exists():
        LOGGER.info("No graveyard file found for %s, starting fresh.", repo)
        return []
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
    except json.JSONDecodeError:
        LOGGER.warning("Invalid JSON in %s; resetting graveyard data.", path)
        return []
    if not isinstance(data, list):
        return []
    LOGGER.info("Loaded %d existing issues for %s.", len(data), repo)
    return data


def save_graveyard(repo: str, issues: list[dict[str, Any]]) -> None:
    path = _graveyard_path(repo)
    path.parent.mkdir(parents=True, exist_ok=True)
    sorted_issues = sorted(issues, key=lambda item: int(item.get("reactions", 0)), reverse=True)

    serializable: list[dict[str, Any]] = []
    for issue in sorted_issues:
        try:
            serializable.append(asdict(GraveyardEntry(**issue)))
        except (TypeError, KeyError):
            # Already a plain dict with extra/missing fields — keep as-is
            serializable.append(issue)

    with path.open("w", encoding="utf-8") as handle:
        json.dump(serializable, handle, indent=2, ensure_ascii=False)
    LOGGER.info("Saved %d issues to %s.", len(serializable), path)


def mark_resurrected(repo: str, issue_number: int) -> None:
    """Set already_resurrected=True for the given issue in the graveyard."""
    issues = load_graveyard(repo)
    updated = False
    for issue in issues:
        if int(issue.get("issue_number", -1)) == issue_number:
            issue["already_resurrected"] = True
            updated = True
            LOGGER.info("Marked issue #%d as resurrected in %s graveyard.", issue_number, repo)
            break
    if updated:
        save_graveyard(repo, issues)
    else:
        LOGGER.warning(
            "Could not find issue #%d in graveyard for %s to mark as resurrected.",
            issue_number,
            repo,
        )


def mark_quality_rejected(repo: str, issue_number: int, reason: str) -> None:
    """Persist a quality rejection so the analyzer does not keep retrying it."""
    issues = load_graveyard(repo)
    updated = False
    for issue in issues:
        if int(issue.get("issue_number", -1)) == issue_number:
            issue["quality_rejected"] = True
            issue["quality_rejection_reason"] = reason
            updated = True
            LOGGER.info(
                "Marked issue #%d as quality_rejected in %s graveyard: %s",
                issue_number,
                repo,
                reason,
            )
            break
    if updated:
        save_graveyard(repo, issues)
    else:
        LOGGER.warning(
            "Could not find issue #%d in graveyard for %s to mark quality_rejected.",
            issue_number,
            repo,
        )


def _request_with_backoff(
    url: str,
    headers: dict[str, str],
    params: dict[str, Any],
    max_attempts: int = 3,
) -> requests.Response | None:
    for attempt in range(max_attempts):
        try:
            response = requests.get(url, headers=headers, params=params, timeout=30)
        except requests.RequestException as error:
            if attempt == max_attempts - 1:
                LOGGER.error("Network error after retries for %s: %s", url, error)
                return None
            time.sleep(2 ** attempt)
            continue

        if response.status_code in (403, 429):
            retry_after = int(response.headers.get("Retry-After", 60))
            LOGGER.warning("Rate limit for %s. Waiting %ss.", url, retry_after)
            time.sleep(retry_after)
            continue

        if response.status_code >= 500:
            if attempt == max_attempts - 1:
                LOGGER.error("GitHub server error %s after retries for %s.", response.status_code, url)
                return None
            time.sleep(2 ** attempt)
            continue

        return response
    return None


def build_search_query(repo: str, now: datetime | None = None) -> str:
    """Open issues with real demand and no activity for MONTHS_STALE_THRESHOLD months."""
    # Search by day, then apply the exact UTC cutoff locally.
    cutoff = stale_cutoff(now) + timedelta(days=1)
    return f"repo:{repo} is:issue is:open reactions:>={MIN_UPVOTES} updated:<{cutoff:%Y-%m-%d}"


def get_repo_issues(repo: str, token: str) -> list[dict[str, Any]]:
    """Return the most-wanted stale open issues of a repo (Search API)."""
    response = _request_with_backoff(
        "https://api.github.com/search/issues",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
        },
        params={"q": build_search_query(repo), "per_page": MAX_ISSUES_PER_REPO, "sort": "reactions", "order": "desc"},
    )
    if response is None:
        return []
    if response.status_code != 200:
        LOGGER.error("Search failed for %s: HTTP %s %s", repo, response.status_code, response.text[:200])
        return []
    return response.json().get("items", [])


def _get_reactions_count(issue: dict[str, Any]) -> int:
    reactions = issue.get("reactions")
    if not isinstance(reactions, dict):
        return 0
    return sum(int(reactions.get(key, 0)) for key in ("+1", "heart", "hooray", "rocket"))


def live_candidate(repo: str, number: int, token: str) -> dict[str, Any] | None:
    response = _request_with_backoff(
        f"https://api.github.com/repos/{repo}/issues/{number}",
        headers={"Authorization": f"Bearer {token}"}, params={},
    )
    if response is None or response.status_code != 200:
        LOGGER.warning("Deferring %s#%s: snapshot unavailable", repo, number)
        return None
    raw = response.json()
    if (not isinstance(raw, dict) or raw.get("number") != number or not is_abandoned(raw) or _is_off_topic_issue(raw)
            or not raw.get("title") or not raw.get("html_url")):
        return None
    entry = asdict(_entry_from_issue(repo, raw))
    entry["author_role"] = str(raw.get("author_association") or "unknown").lower()
    entry["checked_at"] = datetime.now(timezone.utc).isoformat()
    return entry


def _looks_low_quality_issue(issue: dict[str, Any]) -> bool:
    """Return True for jokes, praise and issues without a usable description."""
    title = str(issue.get("title", "")).strip()
    body = str(issue.get("body") or "").strip()
    return len(body) < MIN_QUALITY_BODY_CHARS or any(p.search(title) for p in _LOW_QUALITY_TITLE_PATTERNS)


def is_abandoned(issue: dict[str, Any]) -> bool:
    """An abandoned idea is an open issue with demand that nobody has touched for a year."""
    if "pull_request" in issue or str(issue.get("state", "")).lower() != "open":
        return False
    if _get_reactions_count(issue) < MIN_UPVOTES:
        return False
    try:
        updated = datetime.fromisoformat(str(issue.get("updated_at", "")))
        return updated.tzinfo is not None and updated <= stale_cutoff()
    except ValueError:
        LOGGER.warning("Invalid updated_at on issue #%s; skipping.", issue.get("number"))
        return False


def _entry_from_issue(repo: str, issue: dict[str, Any]) -> GraveyardEntry:
    author_login = str((issue.get("user") or {}).get("login", "unknown"))
    body = str(issue.get("body") or "")[:MAX_BODY_LENGTH]
    labels = [
        str(label.get("name", ""))
        for label in issue.get("labels", [])
        if isinstance(label, dict)
    ]
    return GraveyardEntry(
        repo=repo,
        issue_number=int(issue.get("number", 0)),
        title=str(issue.get("title", "")),
        body=body,
        reactions=_get_reactions_count(issue),
        created_at=str(issue.get("created_at", "")),
        updated_at=str(issue.get("updated_at", "")),
        labels=labels,
        url=str(issue.get("url", "")),
        html_url=str(issue.get("html_url", "")),
        author_login=author_login,
        author_profile=f"https://github.com/{author_login}",
        comments=int(issue.get("comments", 0) or 0),
        state=str(issue.get("state") or "open"),
        state_reason=str(issue.get("state_reason") or ""),
        closed_at=str(issue.get("closed_at") or ""),
        already_resurrected=False,
    )


def scan_repo(repo: str, token: str) -> int:
    LOGGER.info("Scanning %s...", repo)
    existing = load_graveyard(repo)
    existing_issue_numbers = {
        int(item.get("issue_number", 0))
        for item in existing
        if isinstance(item, dict) and "issue_number" in item
    }

    raw_issues = get_repo_issues(repo, token)
    new_entries: list[dict[str, Any]] = []

    for raw_issue in raw_issues:
        issue_number = int(raw_issue.get("number", 0))
        if issue_number in existing_issue_numbers:
            continue
        if not is_abandoned(raw_issue):
            continue
        # Skip bug reports, Q&A questions, and support requests — they are
        # never candidates for resurrection as ideas or features.
        if _is_off_topic_issue(raw_issue):
            LOGGER.info("Skipping off-topic (bug/Q&A) issue: %s#%d", repo, issue_number)
            continue
        if _looks_low_quality_issue(raw_issue):
            LOGGER.info("Skipping low-quality/non-actionable issue: %s#%d", repo, issue_number)
            continue
        entry = _entry_from_issue(repo, raw_issue)
        new_entries.append(asdict(entry))
        LOGGER.info("Qualified issue found: %s#%d (reactions=%d)", repo, issue_number, entry.reactions)

    if new_entries:
        save_graveyard(repo, existing + new_entries)
        LOGGER.info("%s: %d new issues added to graveyard", repo, len(new_entries))
    else:
        LOGGER.info("No new qualifying issues for %s.", repo)

    return len(new_entries)


def scan_issues() -> None:
    """
    Scan repos for abandoned issues, skipping any repo that was recently used
    (within REPO_ROTATION_COOLDOWN_DAYS). This prevents the same repo from
    being picked every single day.
    """
    token = os.environ["GITHUB_TOKEN"]
    rotation = _load_rotation()

    skipped = 0
    for repo in REPOS_TO_SCAN:
        if is_repo_on_cooldown(repo, rotation):
            skipped += 1
            continue
        try:
            scan_repo(repo, token)
        except Exception as error:
            LOGGER.error("Unexpected error scanning %s: %s", repo, error)
        time.sleep(SECONDS_BETWEEN_REPOS)

    if skipped:
        LOGGER.info("[Rotation] %d repo(s) skipped due to cooldown.", skipped)
