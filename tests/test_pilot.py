from datetime import date, datetime, timezone
import json
from pathlib import Path
import sys
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import archive_audit  # noqa: E402
import grounding  # noqa: E402
import pilot  # noqa: E402
import score_card  # noqa: E402
import site_generator  # noqa: E402
import stats  # noqa: E402


def test_private_snapshot_distinguishes_skipped_jobs_and_unavailable_metrics(tmp_path):
    today = date(2026, 12, 31)
    days = [{"timestamp": f"2026-12-{day}T00:00:00Z", "count": 2} for day in range(17, 31)]
    responses = [
        {"uniques": 7, "views": days},
        {"workflow_runs": [{"id": 42, "created_at": "2026-12-28T13:00:00Z",
                            "html_url": "https://github.com/example", "conclusion": "success"}]},
        {"jobs": [{"name": "resurrect", "conclusion": "skipped"}]},
    ]
    with patch.object(pilot, "github", side_effect=responses * 2):
        pilot.save_snapshot(tmp_path, today, {"source_clicks": 0})
        path = pilot.save_snapshot(tmp_path, today, {"case_views": 3})
    row = json.loads(path.read_bytes())
    assert row["repo_views"] == 14 and row["rolling_visitors"] == 7
    assert row["pages_visits"] is None and row["case_views"] == 3 and row["source_clicks"] == 0
    assert "resurrect = skipped" in pilot.report(tmp_path)
    assert len(list(tmp_path.glob("week-*.json"))) == 1


def test_incomplete_traffic_week_is_unknown():
    with patch.object(pilot, "github", side_effect=[{"uniques": 0, "views": []}, {"workflow_runs": []}]):
        result = pilot.snapshot(date.today())
    assert result["repo_views"] is None and result["scheduled_run"] is None


def test_study_does_not_count_anonymous_slot_twice(tmp_path):
    assert "0/5 completed" in pilot.report(tmp_path)
    for slot in range(1, 6):
        pilot.record_session(tmp_path, slot, 121 if slot == 1 else 120, True, True, "none")
    with pytest.raises(FileExistsError):
        pilot.record_session(tmp_path, 1, 15, False, False, "value")
    assert "4 successful" in pilot.report(tmp_path)
    assert "Usability target reached" in pilot.report(tmp_path)


@pytest.mark.parametrize("metrics", [{"source_clicks": -1}, {"unknown": 2}])
def test_bad_metrics_rejected_offline(tmp_path, metrics):
    with pytest.raises(ValueError):
        pilot.save_snapshot(tmp_path, date.today(), metrics)


def test_partial_refresh_cannot_headline_as_open(tmp_path):
    meta = {"repo": "a/b", "title": "Issue", "original_url": "https://github.com/a/b/issues/1",
            "issue_number": 1, "date": "2026-01-01", "pipeline_version": 2, "one_line_why": "reason",
            "impact_score": 8, "resurrection_slug": "case", "upstream": {"state": "open"},
            "refresh_failed": True, "checked_at": "2026-12-19"}
    assert "Refresh failed" in archive_audit.build_banner(meta)
    assert not site_generator.site_entry(meta)["open"]
    assert stats.compute_progress([meta], datetime.now(timezone.utc))["latest"] is None
    target = tmp_path / "card.svg"
    score_card.generate_score_card(meta, target)
    assert "CHECK PENDING" in target.read_text(encoding="utf-8")
    meta.update(refresh_failed=False, upstream={"state": "closed"})
    score_card.generate_score_card(meta, target)
    assert ">CLOSED<" in target.read_text(encoding="utf-8")


def test_merged_change_citation_keeps_exact_link():
    text = "Add keyboard navigation in lists"
    link = "https://github.com/a/b/pull/42"
    source = grounding.Source("PRS", "Merged", "https://github.com/a/b/issues/1", text, ((text, link),))
    raw = [{"claim": "implemented", "source": "PRS", "quote": text}]
    assert grounding.verified_citations(raw, [source])[0]["url"] == link
