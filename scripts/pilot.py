"""Private, read-only GitHub traffic snapshots and local contributor study results."""
from __future__ import annotations

import argparse
import json
import subprocess
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from config import REPO_URL

STORE = Path(".pilot")
REPO = REPO_URL.removeprefix("https://github.com/")
METRICS = ("pages_visits", "case_views", "source_clicks", "search_impressions", "corrections")


def github(path: str) -> dict:
    response = subprocess.run(
        ["gh", "api", f"repos/{REPO}/{path}"], capture_output=True, timeout=30, check=True,
    )
    return json.loads(response.stdout)


def snapshot(today: date) -> dict:
    views = github("traffic/views")
    days = {date.fromisoformat(v["timestamp"][:10]): v["count"] for v in views["views"]}
    # Only complete UTC days. Unique visitors are not additive across days.
    week = [today - timedelta(days=i) for i in range(7, 0, -1)]
    runs = github("actions/workflows/daily-resurrection.yml/runs?event=schedule&per_page=5")
    run = next((r for r in runs["workflow_runs"] if date.fromisoformat(r["created_at"][:10]) in week), None)
    execution = None
    if run:
        jobs = github(f"actions/runs/{int(run['id'])}/jobs")["jobs"]
        execution = {
            "url": run["html_url"], "conclusion": run["conclusion"],
            "jobs": {j["name"]: j["conclusion"] for j in jobs},
        }
    return {
        "from": week[0].isoformat(), "to": week[-1].isoformat(),
        "repo_views": sum(days[d] for d in week) if all(d in days for d in week) else None,
        "rolling_visitors": views["uniques"],
        "rolling_window": [min(days).isoformat(), max(days).isoformat()] if days else None,
        "scheduled_run": execution,
    }


def save_snapshot(base: Path, today: date, metrics: dict) -> Path:
    if any(k not in METRICS or type(v) is not int or v < 0 for k, v in metrics.items()):
        raise ValueError("Metrics must be non-negative integer counts")
    row = snapshot(today)
    base.mkdir(parents=True, exist_ok=True)
    path = base / f"week-{today.isoformat()}.json"
    old = json.loads(path.read_bytes()) if path.exists() else {}
    row.update({name: metrics.get(name, old.get(name)) for name in METRICS})
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(row, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)
    return path


def record_session(base: Path, slot: int, seconds: int, correct_source: bool, justified: bool, obstacle: str) -> None:
    if slot not in range(1, 6) or seconds < 1:
        raise ValueError("Use a unique slot 1–5 and a positive duration")
    base.mkdir(parents=True, exist_ok=True)
    with (base / f"session-{slot}.json").open("x", encoding="utf-8") as file:
        json.dump({"seconds": seconds, "correct_source": correct_source, "justified": justified,
                   "obstacle": obstacle}, file, indent=2)


def report(base: Path) -> str:
    lines = ["# Private pilot report", "", "Unknown counts are shown as —. Rolling visitors overlap across snapshots.",
             "", "| UTC dates | Repo views | Rolling visitors (dates) | Pages visits | Cases | Source clicks | Search impressions | Corrections |",
             "|---|---:|---|---:|---:|---:|---:|---:|"]
    runs = {}
    for path in sorted(base.glob("week-*.json")):
        row = json.loads(path.read_bytes())
        period = " to ".join(row["rolling_window"] or ["unknown"])
        values = [f"{row['from']} to {row['to']}", row["repo_views"], f"{row['rolling_visitors']} ({period})"]
        values.extend(row[k] for k in METRICS)
        lines.append("| " + " | ".join("—" if v is None else str(v) for v in values) + " |")
        run = row["scheduled_run"]
        if run:
            runs[run["url"]] = run
    lines.extend(["", "## Scheduled runs", ""])
    for url, run in runs.items():
        jobs = ", ".join(f"{name} = {value}" for name, value in run["jobs"].items())
        lines.append(f"- [{run['conclusion']}]({url}) · {jobs}")
    sessions = [json.loads(p.read_bytes()) for p in sorted(base.glob("session-*.json"))]
    passed = sum(s["seconds"] <= 120 and s["correct_source"] and s["justified"] for s in sessions)
    lines.extend(["", "## Contributor sessions", "", f"{len(sessions)}/5 completed. {passed} successful."])
    for s in sessions:
        lines.append(f"- {s['seconds']}s · correct source = {s['correct_source']} · justified = {s['justified']} · {s['obstacle']}")
    if len(sessions) == 5:
        lines.append("Usability target reached." if passed >= 4 else "Revise the report and retest.")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    weekly = commands.add_parser("snapshot")
    for metric in METRICS:
        weekly.add_argument("--" + metric.replace("_", "-"), type=int)
    test = commands.add_parser("session")
    test.add_argument("slot", type=int)
    test.add_argument("seconds", type=int)
    test.add_argument("--source", required=True, choices=["correct", "incorrect"])
    test.add_argument("--decision", required=True, choices=["justified", "unsupported"])
    test.add_argument("--obstacle", required=True, choices=["none", "navigation", "understanding", "value", "other"])
    commands.add_parser("report")
    args = parser.parse_args()
    if args.command == "snapshot":
        metrics = {k: v for k, v in vars(args).items() if k in METRICS and v is not None}
        save_snapshot(STORE, datetime.now(timezone.utc).date(), metrics)
    elif args.command == "session":
        record_session(STORE, args.slot, args.seconds, args.source == "correct",
                       args.decision == "justified", args.obstacle)
    STORE.mkdir(exist_ok=True)
    target = STORE / "report.md"
    target.write_text(report(STORE), encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
