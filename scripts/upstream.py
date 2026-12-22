"""Live upstream status of GitHub issues (batched GraphQL).

An issue is only worth resurrecting while it is still open. Search results and
stored graveyard entries go stale, so the status is always re-checked here.
"""
from __future__ import annotations

import logging
import time
from collections.abc import Iterable
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import requests

LOGGER = logging.getLogger(__name__)
GRAPHQL_URL = "https://api.github.com/graphql"
BATCH_SIZE = 25
MAX_WORKERS = 4

IssueKey = tuple[str, int]

_ISSUE_FIELDS = """
state stateReason createdAt closedAt
timelineItems(last: 1, itemTypes: [CLOSED_EVENT]) {
  nodes { ... on ClosedEvent { closer {
    __typename
    ... on PullRequest { merged url }
    ... on Commit { url }
  } } }
}
"""


def _build_query(batch: list[IssueKey]) -> tuple[str, dict[str, Any]]:
    declarations: list[str] = []
    fields: list[str] = []
    variables: dict[str, Any] = {}
    for index, (repo, number) in enumerate(batch):
        owner, name = repo.split("/", 1)
        declarations.append(f"$o{index}: String!, $n{index}: String!, $i{index}: Int!")
        fields.append(
            f"r{index}: repository(owner: $o{index}, name: $n{index}) "
            f"{{ issue(number: $i{index}) {{ {_ISSUE_FIELDS} }} }}"
        )
        variables |= {f"o{index}": owner, f"n{index}": name, f"i{index}": number}
    return f"query({', '.join(declarations)}) {{ {' '.join(fields)} }}", variables


def parse_issue_node(node: dict[str, Any]) -> dict[str, str]:
    """Reduce a GraphQL issue node to the fields the lab publishes."""
    events = (node.get("timelineItems") or {}).get("nodes") or []
    closer = (events[0].get("closer") if events else None) or {}
    fixed_by = ""
    if closer.get("__typename") == "Commit" or closer.get("merged"):
        fixed_by = str(closer.get("url") or "")
    is_open = node.get("state") == "OPEN"
    return {
        "state": "open" if is_open else "closed",
        "created_at": str(node.get("createdAt") or ""),
        "reason": "" if is_open else str(node.get("stateReason") or "").lower(),
        "closed_at": "" if is_open else str(node.get("closedAt") or ""),
        "fixed_by": "" if is_open else fixed_by,
    }


def _post(query: str, variables: dict[str, Any], token: str) -> dict[str, Any]:
    for attempt in range(3):
        try:
            response = requests.post(
                GRAPHQL_URL,
                headers={"Authorization": f"Bearer {token}"},
                json={"query": query, "variables": variables},
                timeout=40,
            )
            if response.status_code == 200:
                return response.json().get("data") or {}
            LOGGER.warning("[Upstream] HTTP %s (attempt %d)", response.status_code, attempt + 1)
        except (requests.RequestException, ValueError) as error:
            LOGGER.warning("[Upstream] %s (attempt %d)", error, attempt + 1)
        time.sleep(2 ** attempt)
    return {}


def fetch_statuses(keys: Iterable[IssueKey], token: str) -> dict[IssueKey, dict[str, str]]:
    """Return live status per issue. Issues that cannot be resolved are absent."""
    ordered = list(dict.fromkeys(keys))
    batches = [ordered[start : start + BATCH_SIZE] for start in range(0, len(ordered), BATCH_SIZE)]
    statuses: dict[IssueKey, dict[str, str]] = {}
    with ThreadPoolExecutor(MAX_WORKERS) as pool:
        for batch, data in zip(batches, pool.map(lambda b: _post(*_build_query(b), token), batches)):
            for index, key in enumerate(batch):
                node = (data.get(f"r{index}") or {}).get("issue")
                if node:
                    statuses[key] = parse_issue_node(node)
    return statuses


_LINKED_PRS = """
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) { issue(number: $number) {
    timelineItems(last: 80, itemTypes: [CROSS_REFERENCED_EVENT]) { nodes {
      ... on CrossReferencedEvent { source {
        ... on PullRequest { title url merged mergedAt repository { nameWithOwner } }
      } }
    } }
  } }
}
"""


def fetch_linked_prs(repo: str, number: int, token: str) -> list[dict[str, str]]:
    """Merged pull requests of the same repo that mention the issue, newest last."""
    owner, name = repo.split("/", 1)
    data = _post(_LINKED_PRS, {"owner": owner, "name": name, "number": number}, token)
    issue = (data.get("repository") or {}).get("issue")
    if not issue:
        raise RuntimeError(f"Could not read linked pull requests for {repo}#{number}")
    prs = [(node or {}).get("source") or {} for node in issue["timelineItems"]["nodes"]]
    return [
        {"title": pr["title"], "url": pr["url"], "merged_at": pr["mergedAt"][:10]}
        for pr in prs
        if pr.get("merged") and pr["repository"]["nameWithOwner"] == repo
    ]


def describe(status: dict[str, str]) -> str:
    """Plain-English status used in banners, README and site."""
    if not status:
        return "unknown"
    if status.get("state") == "open":
        return "still open"
    reasons = {
        "completed": "closed as completed",
        "not_planned": "closed as not planned",
        "duplicate": "closed as duplicate",
    }
    return reasons.get(status.get("reason", ""), "closed")
