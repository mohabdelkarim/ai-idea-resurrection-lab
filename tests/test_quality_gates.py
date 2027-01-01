"""Unit tests for resurrection lab quality gates."""
from __future__ import annotations

import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from analyzer import (  # noqa: E402
    _ABSENCE,
    _DELIVERED,
    _PRETEND_CODE,
    AnalysisRejected,
    _coerce_metadata,
    _documented_url,
    _fails_post_analysis_quality,
    _has_generic_filler,
    _is_by_design_rejected,
    _format_rfc,
    _generate_metadata,
    _normalize_tags,
    _rfc_has_required_sections,
    _sanitize_raw_json,
    _strip_source_ids,
    _triage,
    validate_analysis,
)
from generator import _safe_format, build_meta, write_analysis_md  # noqa: E402
from poc_validator import normalize_code, validate_poc_code  # noqa: E402
from scanner import build_search_query, is_abandoned  # noqa: E402
from scoring import demand_score  # noqa: E402
from archive_audit import build_banner  # noqa: E402
from grounding import (  # noqa: E402
    Source,
    _pick_comments,
    referenced_issues,
    ungrounded_terms,
    verified_citations,
)
from site_generator import build_site, site_entry  # noqa: E402
from stats import compute_progress  # noqa: E402
from upstream import parse_issue_node  # noqa: E402


def test_sanitize_raw_json_escapes_newlines_inside_strings() -> None:
    raw = '{"a": "line1\nline2"}'
    cleaned = _sanitize_raw_json(raw)
    assert json.loads(cleaned)["a"] == "line1\nline2"


def test_by_design_not_planned() -> None:
    assert _is_by_design_rejected({"labels": [], "state_reason": "not_planned"})


def test_by_design_label() -> None:
    assert _is_by_design_rejected({"labels": [{"name": "wontfix"}], "state_reason": None})


def test_normalize_tags_allowlist_only() -> None:
    tags = _normalize_tags(["rust", "MadeUpFramework", "llm"])
    assert "rust" in [t.lower() for t in tags] or any(t.lower() == "rust" for t in tags)
    assert all("madeup" not in t.lower() for t in tags)


def test_generic_filler_detected() -> None:
    text = (
        "Due to ecosystem maturity and growing adoption plus significant progress "
        "in recent years, the landscape has evolved with modern tooling."
    )
    assert _has_generic_filler(text)


def test_impact_gate_no_comment_bypass() -> None:
    issue = {"comments": 50, "reactions": 100}
    analysis = {"impact_score": 2}
    rejected, _ = _fails_post_analysis_quality(issue, analysis)
    assert rejected is True


def test_coerce_disables_poc_for_unsupported_repo() -> None:
    parsed = {
        "impact_score": 7,
        "effort_hours": 30,
        "death_year": 2020,
        "has_poc": True,
        "rfc_needed": False,
        "poc_language": "python",
        "technology_tags": ["rust"],
        "one_line_summary": "This is a complete ten word summary here now.",
        "one_line_why": "Because Rust async traits finally make this feasible today.",
        "why_it_died": "x" * 100,
        "why_2026_changes_it": "y" * 100,
        "modern_design": "z" * 100,
    }
    out = _coerce_metadata(parsed, {"repo": "rails/rails", "updated_at": "2020-01-01T00:00:00Z"})
    assert out["has_poc"] is False


def test_validate_rejects_clustered_effort() -> None:
    data = {
        "why_it_died": "a" * 100,
        "why_2026_changes_it": "Rust 1.75 async traits and tokio make this workable now with PEP 696.",
        "modern_design": "c" * 100,
        "next_step": "d" * 100,
        "one_line_summary": "Ten words make this summary long enough ok.",
        "one_line_why": "Ten words make this why line long enough ok.",
        "effort_hours": 40,
        "impact_score": 6,
        "technology_tags": ["rust"],
        "has_poc": False,
        "rfc_needed": False,
        "poc_language": "",
        "death_year": 2020,
        "abandoned_date": "2020-01-01",
        "quality_flags": ["clustered_effort_without_justification"],
    }
    ok, errors = validate_analysis(data)
    assert ok is False
    assert any("effort_hours" in e for e in errors)


def test_safe_format_preserves_braces_in_values() -> None:
    out = _safe_format("Body: {body}", body="use {foo} and {bar}")
    assert out == "Body: use {foo} and {bar}"


def test_build_meta_includes_validation_fields() -> None:
    meta = build_meta(
        {"repo": "golang/go", "issue_number": 1, "title": "t", "reactions": 1, "html_url": "u"},
        {
            "abandoned_date": "2020",
            "one_line_why": "why",
            "one_line_summary": "sum",
            "impact_score": 5,
            "effort_hours": 10,
            "has_poc": True,
            "rfc_needed": False,
            "poc_language": "go",
            "poc_validated": True,
            "poc_validation_error": "",
            "quality_flags": [],
            "technology_tags": ["go"],
        },
        "2026-08-15",
        "2026-08-15_golang-go_1",
    )
    assert meta["poc_validated"] is True
    assert "poc_validation_error" in meta


def test_poc_validator_python_ok() -> None:
    code = "def main() -> None:\n    print(1)\n\nif __name__ == '__main__':\n    main()\n"
    result = validate_poc_code(code, "python")
    assert result.ok is True


def test_poc_validator_python_syntax_error() -> None:
    result = validate_poc_code("def broken(:\n  pass\n", "python")
    assert result.ok is False


def test_poc_validator_unsupported_language() -> None:
    result = validate_poc_code("puts 'hi'", "ruby")
    assert result.ok is False


def test_analysis_rejected_type() -> None:
    with pytest.raises(AnalysisRejected):
        raise AnalysisRejected("bad")


# --- Source of issues -------------------------------------------------------

def _raw_issue(**overrides: object) -> dict:
    return {"state": "open", "reactions": {"+1": 100}, "updated_at": "2020-01-01T00:00:00Z", **overrides}


def test_only_stale_open_issues_with_demand_qualify() -> None:
    assert is_abandoned(_raw_issue())
    assert not is_abandoned(_raw_issue(state="closed"))
    assert not is_abandoned(_raw_issue(reactions={"+1": 3}))
    assert not is_abandoned(_raw_issue(updated_at=datetime.now(timezone.utc).isoformat()))
    assert not is_abandoned(_raw_issue(pull_request={"url": "x"}))


def test_search_query_targets_open_stale_issues() -> None:
    query = build_search_query("cli/cli", datetime(2026, 12, 22, tzinfo=timezone.utc))
    assert query == "repo:cli/cli is:issue is:open reactions:>=20 updated:<2025-12-23"


def test_upstream_status_reports_the_fixing_pr() -> None:
    closer = {"__typename": "PullRequest", "merged": True, "url": "https://x/pull/1"}
    node = {"state": "CLOSED", "stateReason": "COMPLETED", "closedAt": "2025-01-01T00:00:00Z",
            "timelineItems": {"nodes": [{"closer": closer}]}}
    assert parse_issue_node(node)["fixed_by"] == "https://x/pull/1"
    closer["merged"] = False
    assert parse_issue_node(node)["fixed_by"] == ""
    assert parse_issue_node({"state": "OPEN"})["state"] == "open"


# --- Grounding --------------------------------------------------------------

OPEN_WEBUI = [
    Source("ISSUE", "Original issue", "https://i", "Users should be able to create **collections** for themselves"),
    Source("REPO", "Repository facts", "https://r", "Languages: Svelte, Python"),
    Source("package.json", "Dependencies", "https://p", "svelte ^5.59.2\nvite ^5.4.0"),
]


def test_invented_stack_is_detected() -> None:
    # Published on 2026-12-21 for a Svelte and FastAPI project.
    text = "Prisma 5 offers multi\u2011tenant patterns and NextAuth.js 5 integrates with Next.js. LangChain 0.2 helps."
    found = ungrounded_terms(text, OPEN_WEBUI)
    assert {"Prisma", "NextAuth.js", "Next.js", "LangChain", "0.2"} <= set(found)


def test_real_stack_and_plain_words_are_accepted() -> None:
    assert ungrounded_terms("Add a Svelte page, built with Vite, and express the rule once.", OPEN_WEBUI) == []


def test_only_verbatim_quotes_survive() -> None:
    kept = verified_citations(
        [
            {"claim": "ok", "source": "ISSUE", "quote": "able to create collections for themselves."},
            {"claim": "made up", "source": "ISSUE", "quote": "admins can already do this everywhere"},
            {"claim": "wrong source", "source": "C9", "quote": "able to create collections"},
            {"claim": "too short", "source": "ISSUE", "quote": "Users"},
            "not a dict",
        ],
        OPEN_WEBUI,
    )
    assert [item["claim"] for item in kept] == ["ok"]


def test_demand_score_is_monotonic_and_bounded() -> None:
    assert demand_score(0, 0, 0) == 1
    assert demand_score(10**6, 10**6, 10**6) == 10
    assert demand_score(25, 10, 50_000) < demand_score(400, 10, 50_000)


# --- PoC gate ---------------------------------------------------------------

def test_double_escaped_code_is_restored() -> None:
    assert normalize_code('import os\\nprint(\\"a\\")\\n\\nx = 1') == 'import os\nprint("a")\n\nx = 1\n'
    untouched = 'a = 1\nb = 2\nc = 3\nprint("x\\n\\n\\n")\n'
    assert normalize_code(untouched) == untouched


@pytest.mark.skipif(shutil.which("tsc") is None, reason="tsc not installed")
def test_typescript_is_parsed_as_typescript() -> None:
    good = 'import * as vscode from "vscode";\ninterface Doc { id: string }\nclass A { constructor(private readonly d: Doc) {} }\n'
    assert validate_poc_code(good, "typescript").ok
    assert not validate_poc_code("interface Doc { id: ", "typescript").ok


def test_missing_toolchain_is_reported_as_skipped(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("poc_validator.shutil.which", lambda _name: None)
    assert validate_poc_code("package main", "go").skipped


# --- Publishing -------------------------------------------------------------

def _meta(**overrides: object) -> dict:
    return {"title": "</script><b>x", "repo": "a/b", "issue_number": 1, "date": "2026-12-28", "impact_score": 7,
            "one_line_why": "why", "original_url": "https://i", "resurrection_slug": "s", "pipeline_version": 2,
            "upstream": {"state": "open"}, **overrides}


def test_archive_never_mixes_into_headline_numbers() -> None:
    old = _meta(pipeline_version=1, has_poc=True, impact_score=9, upstream={"state": "closed", "reason": "not_planned"})
    progress = compute_progress([old, _meta(poc_validated=True)], datetime(2026, 12, 28, tzinfo=timezone.utc))
    assert (progress["sourced_total"], progress["archive_total"]) == (1, 1)
    assert progress["archive_upstream"]["not_planned"] == 1
    assert [e["impact_score"] for e in progress["top_demand"]] == [7]


def test_banner_only_where_needed() -> None:
    assert build_banner(_meta()) == ""
    assert "closed as completed" in build_banner(_meta(upstream={"state": "closed", "reason": "completed"}))
    assert "Archived" in build_banner(_meta(pipeline_version=1))


def test_site_escapes_titles_and_hides_unchecked_claims(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(ROOT)
    monkeypatch.setattr("site_generator.load_all_metas", lambda: [_meta()])
    assert build_site(tmp_path) == 1
    html = (tmp_path / "index.html").read_text(encoding="utf-8")
    assert "</script><b>x" not in html and "{{" not in html
    assert site_entry(_meta(pipeline_version=1))["why"] == ""


def test_site_entry_carries_the_dates_behind_the_timeline() -> None:
    status = {"state": "closed", "created_at": "2019-06-12T14:41:30Z", "closed_at": "2023-01-02T00:00:00Z"}
    entry = site_entry(_meta(upstream=status, abandoned_date="2021-11-26T23:21:15Z"))
    assert (entry["opened"], entry["quiet"], entry["closed"]) == ("2019-06-12", "2021-11-26", "2023-01-02")


def test_long_summary_is_rejected_not_cut_in_half() -> None:
    sentence = " ".join(["word"] * 35) + "."
    out = _coerce_metadata({"one_line_summary": sentence, "effort_hours": 5}, {"repo": "cli/cli"})
    assert out["one_line_summary"] == sentence


def test_triage_accepts_only_unmet_requests(monkeypatch: pytest.MonkeyPatch) -> None:
    verdict: dict = {"status": "unmet", "demo": True}
    monkeypatch.setattr("analyzer._call_api", lambda *_args: verdict)
    assert _triage(None, {}, OPEN_WEBUI) is True
    for status in ("delivered", "declined", "not_a_feature", "", "maybe"):
        verdict["status"] = status
        with pytest.raises(AnalysisRejected):
            _triage(None, {}, OPEN_WEBUI)


def test_draft_that_admits_delivery_is_caught() -> None:
    # From a trial run on pytorch/pytorch#47702.
    assert _DELIVERED.search('The latest release supports the "mps" device, meaning the core request has been addressed.')
    assert not _DELIVERED.search("Users still work around this with a shell script.")


def test_pretend_code_is_caught() -> None:
    assert _PRETEND_CODE.search("def matmul_mock(a, b):")
    assert _PRETEND_CODE.search("# Thin wrapper simulating a device")
    assert not _PRETEND_CODE.search("def parse(line: str) -> list[str]:")


def test_draft_is_published_only_after_a_clean_review(monkeypatch: pytest.MonkeyPatch) -> None:
    sentence = "Users want to create their own collections of documents in the Svelte interface."
    draft = {
        "why_it_died": sentence, "why_2026_changes_it": sentence, "modern_design": sentence, "next_step": sentence,
        "one_line_summary": sentence, "one_line_why": sentence, "effort_hours": 30,
        "effort_justification": "Tests and docs.", "technology_tags": ["python"],
        "evidence": [
            {"claim": "need", "source": "ISSUE", "quote": "able to create collections"},
            {"claim": "stack", "source": "REPO", "quote": "Languages: Svelte, Python"},
        ],
    }
    reviews = [["unsupported claim"], []]
    prompts: list[str] = []

    def fake_api(_client: object, _system: str, prompt: str, _tokens: int, label: str) -> dict:
        prompts.append(prompt)
        return {"problems": reviews.pop(0)} if label.endswith("review") else dict(draft)

    monkeypatch.setattr("analyzer._call_api", fake_api)
    issue = {"repo": "open-webui/open-webui", "issue_number": 1, "updated_at": "2024-01-01"}
    assert _generate_metadata(None, issue, OPEN_WEBUI, 6)["impact_score"] == 6
    assert "unsupported claim" in prompts[2] and not reviews

    reviews = [["bad"]] * 3
    with pytest.raises(AnalysisRejected):
        _generate_metadata(None, issue, OPEN_WEBUI, 6)


def test_rfc_titles_become_headings() -> None:
    raw = "Summary\nText\n\n**Motivation**\nText\n3. Detailed Design\nx\n## Drawbacks\nx\nAlternatives:\nx\nUnresolved Questions\nx"
    text = _format_rfc(raw)
    assert _rfc_has_required_sections(text)
    assert text.startswith("## Summary\n\nText")
    assert not _rfc_has_required_sections(_format_rfc("Summary\nonly"))


def test_source_ids_never_reach_the_page() -> None:
    assert _strip_source_ids("Concerns were raised (C4) and moved (C5, C6). See [REF1].") == "Concerns were raised and moved. See."
    assert _strip_source_ids("as proposed in comments C2 and C3.") == "as proposed in earlier comments."
    assert _strip_source_ids("Call passive() (optional).") == "Call passive() (optional)."


def _fake_repo_ids(monkeypatch, ids: dict[str, int]) -> None:
    def fake_get(path, token, params=None):
        name = path.removeprefix("/repos/").lower()
        return {"id": ids[name]} if name in ids else None

    monkeypatch.setattr("grounding._get", fake_get)


def test_follow_up_issues_are_found_across_renames(monkeypatch) -> None:
    _fake_repo_ids(monkeypatch, {"react/react": 1, "facebook/react": 1})
    texts = ["see https://github.com/facebook/react/issues/6436", "Filed https://github.com/facebook/react/issues/19651 now"]
    assert referenced_issues(texts, "react/react", 6436, "t") == [19651]


def test_links_to_other_repositories_are_ignored(monkeypatch) -> None:
    _fake_repo_ids(monkeypatch, {"react/react": 1, "facebook/react": 1, "atlassian/react-beautiful-dnd": 2})
    texts = [
        "https://github.com/atlassian/react-beautiful-dnd/issues/413",
        "https://github.com/facebook/react/issues/19651",
        "https://github.com/gone/deleted/issues/7",
        "https://github.com/atlassian/react-beautiful-dnd/issues/19000",
    ]
    assert referenced_issues(texts, "react/react", 6436, "t") == [19651]


def test_same_number_elsewhere_does_not_hide_the_local_issue(monkeypatch) -> None:
    _fake_repo_ids(monkeypatch, {"react/react": 1, "facebook/jsx": 3})
    texts = ["https://github.com/React/react/issues/65", "https://github.com/facebook/jsx/issues/65"]
    assert referenced_issues(texts, "react/react", 6436, "t") == [65]


def test_a_first_experiment_is_required() -> None:
    text = dict.fromkeys(("why_it_died", "why_2026_changes_it", "modern_design"), "x" * 100)
    errors = validate_analysis({**_coerce_metadata(text, {"repo": "a/b"}), "impact_score": 5})[1]
    assert any(error.startswith("next_step too short") for error in errors)


def test_current_api_must_be_a_link_from_the_sources() -> None:
    sources = [Source("C1", "comment", "https://github.com/a/b/issues/1",
                      "See [the docs](https://example.dev/reference/events). Also https://github.com/a/b/pull/2.")]
    assert _documented_url("https://example.dev/reference/events", sources) == "https://example.dev/reference/events"
    for invented in ("https://example.dev/reference", "https://invented.dev/api", "https://github.com/a/b/pull/2",
                     "javascript:alert(1)", None):
        assert _documented_url(invented, sources) == ""


def test_experiment_and_api_link_are_published(tmp_path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(Path(__file__).resolve().parents[1])
    analysis = {"next_step": "Move one item and record the position.", "current_api": "https://example.dev/api"}
    meta = build_meta({}, analysis, "2027-01-01", "folder")
    assert meta["next_step"] == analysis["next_step"] and meta["current_api"] == analysis["current_api"]
    write_analysis_md(tmp_path, {}, analysis)
    page = (tmp_path / "analysis.md").read_text(encoding="utf-8")
    assert "## First experiment" in page and analysis["next_step"] in page and "{next_step}" not in page


@pytest.mark.parametrize("text", [
    "As of the latest release there is no indication that NestedTensor has been merged into PyTorch.",
    "The repository still contains no Hunyuan integration and the licensing concern remains unaddressed.",
    "No maintainer has responded with a decision.",
    "The feature is on the roadmap, but no implementation has been released up to the latest version.",
])
def test_absence_claims_are_caught(text: str) -> None:
    assert _ABSENCE.search(text)


@pytest.mark.parametrize("text", [
    "The thread does not say why work stopped.",
    "A member said the feature will be considered after the stable release.",
    "There is no built-in way to choose this from a config file, the author writes.",
])
def test_ordinary_statements_are_not_absence_claims(text: str) -> None:
    assert not _ABSENCE.search(text)


def test_only_a_project_member_can_be_quoted_as_maintainer() -> None:
    sources = [
        Source("C1", "Comment by someone (none, 2025-06-06)", "https://x/1", "why do you mark it as completed?"),
        Source("C2", "Comment by owner (member, 2025-06-06)", "https://x/2", "I put a very low priority on this."),
    ]
    kept = verified_citations([
        {"source": "C1", "claim": "A maintainer asked why it was marked completed.",
         "quote": "why do you mark it as completed?"},
        {"source": "C2", "claim": "A maintainer gave it a very low priority.",
         "quote": "I put a very low priority on this."},
    ], sources)
    assert [item["url"] for item in kept] == ["https://x/2"]


def test_maintainer_replies_are_always_sampled() -> None:
    def comment(number: int, role: str = "NONE", reactions: int = 0) -> dict:
        return {"body": f"comment {number}", "author_association": role,
                "reactions": {"total_count": reactions}, "user": {"type": "User"}}

    comments = [comment(n, reactions=9 if n < 4 else 0) for n in range(16)]
    comments[8] = comment(8, "MEMBER")
    assert "comment 8" in [item["body"] for item in _pick_comments(comments)]
