"""Replay a synthetic issue and recorded model responses without network or secrets."""
from __future__ import annotations

import contextlib
import json
import os
import shutil
import tempfile
from pathlib import Path
from unittest.mock import patch, Mock

from runner import run_pipeline
from site_generator import build_site

ROOT = Path(__file__).resolve().parents[1]
REPO = "example/collections"
QUOTE = "Readers want to save related articles together in named collections."
COMMENT = "I lose my place every time I switch between reading lists."
RAW = {
    "number": 7, "state": "open", "title": "Offline demo · Save articles in named collections",
    "body": QUOTE + " I have to scroll through hundreds of saved links when I want to find the articles I was reading for a particular project.",
    "html_url": "https://github.com/example/collections/issues/7",
    "reactions": {"+1": 125}, "comments": 1, "created_at": "2018-03-12T12:00:00Z",
    "updated_at": "2019-10-12T12:00:00Z",
}


def source(path, token, params=None):
    if path.endswith("/comments"):
        return [{"body": COMMENT, "html_url": RAW["html_url"] + "#issuecomment-1"}]
    if path == f"/repos/{REPO}":
        return {"stargazers_count": 16000}
    return None


def response(client, system, prompt, budget, label):
    if label.endswith("triage"):
        return {"status": "unmet", "demo": False}
    if label.endswith("review"):
        return {"problems": []}
    assert QUOTE in prompt and COMMENT in prompt
    return {
        "one_line_summary": "Readers need a way to group saved articles by project and resume reading.",
        "one_line_why": "Finding a saved article in a long list takes time away from reading.",
        "why_it_died": "The thread describes lost reading positions but contains no decision about the proposed collection model.",
        "why_2026_changes_it": "The available thread gives no evidence that named collections have shipped since the original request.",
        "modern_design": "Try moving one saved article between two named lists and verify the reading position survives the move.",
        "next_step": "Save one article into two named lists, move between them, and record whether the reading position survives.",
        "effort_hours": 22, "technology_tags": ["python"],
        "evidence": [{"source": "ISSUE", "quote": QUOTE, "claim": "Readers need groups."},
                     {"source": "C1", "quote": COMMENT, "claim": "Switching lists loses position."}],
    }


@contextlib.contextmanager
def sandbox():
    """A temporary checkout with GitHub and the model replaced by fixtures."""
    with tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp), contextlib.ExitStack() as stack:
        shutil.copytree(ROOT / "templates", "templates")
        stack.enter_context(patch.dict(os.environ, {"GITHUB_TOKEN": "fixture", "GROQ_API_KEY": "fixture"}, clear=True))
        for name, value in {
            "scanner.REPOS_TO_SCAN": [REPO], "scanner.SECONDS_BETWEEN_REPOS": 0,
            "scanner.get_repo_issues": lambda repo, token: [RAW],
            "scanner._request_with_backoff": lambda *a, **kw: Mock(status_code=200, json=lambda: RAW),
            "grounding._get": source, "grounding.fetch_linked_prs": lambda *args: [],
            "analyzer._call_api": response, "analyzer.Groq": Mock(),
        }.items():
            stack.enter_context(patch(name, value))
        yield


def replay(out: Path) -> None:
    out = out.resolve()
    with sandbox():
        run_pipeline()
        meta = next(Path("resurrections").glob("*/meta.json"))
        assert json.loads(meta.read_text(encoding="utf-8"))["evidence_count"] == 2
        build_site(out)


if __name__ == "__main__":
    replay(Path("_demo"))
    print("Open _demo/index.html. All demo data and links are fictional.")
