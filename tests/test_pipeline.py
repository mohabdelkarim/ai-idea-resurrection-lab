"""Regression tests for publication boundaries. No tokens or provider calls."""
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import Mock, patch
from xml.etree import ElementTree

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import analyzer  # noqa: E402
import archive_audit  # noqa: E402
import demo  # noqa: E402
import grounding  # noqa: E402
import poc_validator  # noqa: E402
import runner  # noqa: E402
import scanner  # noqa: E402
import site_generator  # noqa: E402
import stats  # noqa: E402


@pytest.mark.parametrize("changes,eligible", [
    ({"reactions": {"+1": 19}}, False),
    ({"reactions": {"+1": 19, "heart": 1}}, True),
    ({"reactions": {"-1": 30, "total_count": 30}}, False),
    ({"state": "closed"}, False),
    ({"updated_at": "2026-12-29T05:46:21Z"}, False),
    ({"updated_at": "2025-12-31T00:00:00Z"}, True),
])
def test_live_snapshot(changes, eligible):
    now = datetime(2026, 12, 31, tzinfo=timezone.utc)
    raw = dict(demo.RAW, **changes, number=1005)
    response = Mock(status_code=200, json=lambda: raw)
    with patch.object(scanner, "_request_with_backoff", return_value=response), patch.object(scanner, "datetime", wraps=datetime) as clock:
        clock.now.return_value = now
        assert bool(scanner.live_candidate("ollama/ollama", 1005, "fixture")) == eligible


def test_snapshot_unavailable():
    with patch.object(scanner, "_request_with_backoff", return_value=Mock(status_code=404)):
        assert scanner.live_candidate("a/b", 7, "fixture") is None


def test_current_comment_count_drives_pagination():
    pages = []

    def get(path, token, params=None):
        if path.endswith("/comments"):
            pages.append(params["page"])
        return demo.source(path, token, params)

    raw = dict(demo.RAW, comments=101)
    with patch.object(scanner, "_request_with_backoff", return_value=Mock(status_code=200, json=lambda: raw)):
        issue = scanner.live_candidate(demo.REPO, 7, "fixture")
    with patch.object(grounding, "_get", get), patch.object(grounding, "fetch_linked_prs", return_value=[]):
        grounding.collect_sources(issue, "fixture")
    assert pages == [1, 2]


def test_empty_duplicate_and_coverage_quotes():
    source = grounding.Source("C1", "comment", "url", demo.QUOTE)
    note = grounding.Source("NOTE", "coverage", "url", demo.COMMENT)
    raw = [{"claim": "claim", "quote": q, "source": "C1"} for q in (
        "." * 60, "*_" * 40, demo.QUOTE, demo.QUOTE.upper(), "**" + demo.QUOTE + "**"
    )]
    raw.append({"claim": "coverage", "source": "NOTE", "quote": demo.COMMENT})
    assert len(grounding.verified_citations(raw, [note, source])) == 1


@pytest.mark.parametrize("status,message,after,calls", [
    (401, "credentials", "1", 1), (429, "requests per day", "2", 1),
    (429, "quota", "120", 1), (429, "slow down", "12", 4), (503, "busy", "3", 4),
])
def test_provider_budget(status, message, after, calls):
    error = RuntimeError(message)
    error.status_code = status
    error.response = Mock(headers={"retry-after": after})
    client = Mock()
    client.chat.completions.create.side_effect = error
    with patch("analyzer.time.sleep") as sleep, pytest.raises((ValueError, RuntimeError)):
        analyzer._call_api(client, "system", "prompt", 100, "test")
    assert client.chat.completions.create.call_count == calls
    assert sleep.call_count == calls - 1
    if calls > 1:
        sleep.assert_called_with(float(after))


def test_tool_failure_blocks_poc():
    with patch("poc_validator.shutil.which", return_value="tsc"), patch("poc_validator.subprocess.run") as run:
        run.return_value = Mock(returncode=1, stderr="internal failure", stdout="")
        assert poc_validator.validate_poc_code("const x = 1", "typescript").status == "failed"
        run.side_effect = poc_validator.subprocess.TimeoutExpired("node", 90)
        assert poc_validator.validate_poc_code("const x = 1", "typescript").status == "skipped"


@pytest.mark.skipif(not shutil.which("tsc"), reason="requires TypeScript")
def test_syntax_is_distinct_from_type_check():
    assert poc_validator.validate_poc_code("const x: number = 'text'", "typescript").status == "syntax"
    assert not poc_validator.validate_poc_code("const x = ;", "javascript").ok


def test_schema_and_evidence_are_independent():
    assert not stats.is_sourced({"pipeline_version": 1})
    assert stats.is_sourced({"pipeline_version": 2})
    assert stats.is_sourced({"pipeline_version": 3, "evidence_level": "verified"})
    assert not stats.is_sourced({"pipeline_version": 3})


def test_partial_refresh_preserves_last_check(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    for i in [1, 2]:
        folder = Path("resurrections") / str(i)
        folder.mkdir(parents=True)
        meta = {"repo": "a/b", "issue_number": i, "upstream": {"state": "open"}, "checked_at": "old"}
        (folder / "meta.json").write_text(json.dumps(meta))
    with patch("archive_audit.fetch_statuses", return_value={("a/b", 1): {"state": "closed"}}):
        archive_audit.audit_resurrections("fixture")
    changed, unchanged = [json.loads(Path(f"resurrections/{i}/meta.json").read_text()) for i in [1, 2]]
    assert not changed["refresh_failed"] and changed["checked_at"] != "old"
    assert unchanged["refresh_failed"] and unchanged["checked_at"] == "old"
    assert unchanged["upstream"]["state"] == "open"


def test_replay_twice(tmp_path):
    with patch("socket.socket.connect", side_effect=AssertionError("network")):
        for i in [1, 2]:
            demo.replay(tmp_path / str(i))
    for relative in ("index.html", "sitemap.xml"):
        assert (tmp_path / "1" / relative).read_bytes() == (tmp_path / "2" / relative).read_bytes()
    detail = next((tmp_path / "1/cases").glob("*/index.html")).read_text(encoding="utf-8")
    assert demo.COMMENT in detail and "issuecomment-1" in detail
    assert len(ElementTree.parse(tmp_path / "1/sitemap.xml").getroot()) == 2


@pytest.mark.parametrize("target", ["generator.write_poc_files", "readme_generator.update_readme"])
def test_failed_analysis_cannot_publish(tmp_path, target):
    with patch(target, side_effect=OSError("disk full")), patch.object(runner, "_promote") as publish:
        with pytest.raises(OSError, match="disk full"):
            demo.replay(tmp_path / "output")
        publish.assert_not_called()


def test_corrupt_metadata_fails_build(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    folder = Path("resurrections/broken")
    folder.mkdir(parents=True)
    (folder / "meta.json").write_text("{")
    with pytest.raises(ValueError, match="broken"):
        site_generator.build_site(tmp_path / "out")


@pytest.mark.parametrize("count", [0, 1, 10])
def test_static_open_cases_only(tmp_path, monkeypatch, count):
    monkeypatch.chdir(ROOT)
    base = json.loads(next((ROOT / "resurrections").glob("2026-12-22_react*/meta.json")).read_bytes())
    closed = dict(base, title="Closed case", upstream={"state": "closed"})
    items = [dict(base, resurrection_slug=f"case-{i}") for i in range(count)]
    with patch("site_generator.load_all_metas", return_value=[closed, *items]):
        site_generator.build_site(tmp_path)
    static = (tmp_path / "index.html").read_text(encoding="utf-8").split('<script id="data"')[0]
    assert "Closed case" not in static
    assert static.count('class="request"') == count
    assert len(list((tmp_path / "cases").glob("*/index.html"))) == count + 1


def test_publish_rollback_after_files_replaced(tmp_path):
    root, work = tmp_path / "root", tmp_path / "work"
    root.mkdir()
    (work / "stats").mkdir(parents=True)
    (root / "README.md").write_text("refreshed")
    (work / "README.md").write_text("partial")
    (work / "stats/progress.json").write_text("{}")
    with pytest.raises(OSError):
        runner._promote(root, work, Path("resurrections/missing"))
    assert (root / "README.md").read_text() == "refreshed"
    assert not (root / "stats/progress.json").exists()


def test_register_links_and_archive_boundary(tmp_path, monkeypatch):
    from html.parser import HTMLParser
    from urllib.parse import urlsplit

    class Links(HTMLParser):
        def handle_starttag(self, tag, attrs):
            values = dict(attrs)
            link = values.get("href") or values.get("src")
            if link and not urlsplit(link).scheme and not link.startswith("#"):
                target = (page.parent / urlsplit(link).path).resolve()
                assert target.is_relative_to(tmp_path.resolve()) and target.is_file(), link

    monkeypatch.chdir(ROOT)
    site_generator.build_site(tmp_path)
    for page in tmp_path.rglob("*.html"):
        Links().feed(page.read_text(encoding="utf-8"))
    metas = stats.load_all_metas()
    for meta in metas:
        slug = meta["resurrection_slug"]
        assert (ROOT / "resurrections" / slug / "analysis.md").is_file()
        assert (tmp_path / "cases" / slug / "index.html").is_file() == stats.is_sourced(meta)
    assert len(ElementTree.parse(tmp_path / "sitemap.xml").getroot()) == 1 + sum(map(stats.is_sourced, metas))


def test_unsafe_url_or_slug_is_rejected():
    meta = json.loads(next((ROOT / "resurrections").glob("2026-12-22_react*/meta.json")).read_bytes())
    for change in ({"original_url": "javascript:void(0)"}, {"resurrection_slug": "../outside"}):
        with pytest.raises(ValueError):
            site_generator.site_entry(dict(meta, **change))


def _reject(client, system, prompt, budget, label):
    return {"status": "delivered", "demo": False, "reason": "Shipped already."}


def _marked() -> list[dict]:
    return [i for f in Path("graveyard").glob("*.json") for i in json.loads(f.read_text(encoding="utf-8"))
            if i.get("quality_rejected")]


def test_successful_run_reports_analysed():
    with demo.sandbox():
        assert runner.run_pipeline() == "analysed"


def test_rejected_run_keeps_the_rejection():
    with demo.sandbox(), patch("analyzer._call_api", _reject):
        assert runner.run_pipeline() == "rejected"
        assert len(_marked()) == 1
        assert not list(Path("resurrections").glob("*/meta.json"))


def test_run_without_candidates_is_not_a_failure():
    with demo.sandbox(), patch("scanner.get_repo_issues", lambda repo, token: []):
        assert runner.run_pipeline() == "no_candidate"


def test_provider_outage_is_reported_and_rejects_nothing():
    outage = analyzer.ProviderUnavailable("quota")
    with demo.sandbox(), patch("analyzer._call_api", side_effect=outage):
        assert runner.run_pipeline() == "provider_unavailable"
        assert not _marked()


def test_exhausted_retries_are_a_provider_outage():
    error = RuntimeError("busy")
    error.status_code = 503
    error.response = Mock(headers={"retry-after": "1"})
    client = Mock()
    client.chat.completions.create.side_effect = error
    with patch("analyzer.time.sleep"), pytest.raises(analyzer.ProviderUnavailable):
        analyzer._call_api(client, "system", "prompt", 100, "test")
