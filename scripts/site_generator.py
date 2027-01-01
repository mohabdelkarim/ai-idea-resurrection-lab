"""Build the static site (index, case pages, robots and sitemap) from meta files."""
from __future__ import annotations

import argparse
import json
import re
from html import escape
from pathlib import Path
from string import Template
from typing import Any
from urllib.parse import urlencode, urlsplit

from config import REPO_URL, SITE_URL, TEMPLATES_FOLDER
from stats import is_sourced, load_all_metas
from upstream import describe


def external(url: str) -> str:
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise ValueError(f"Unsafe link: {url}")
    return url


def site_entry(meta: dict[str, Any]) -> dict[str, Any]:
    status = meta.get("upstream") or {}
    sourced = is_sourced(meta)
    slug = meta["resurrection_slug"]
    if not re.fullmatch(r"[a-zA-Z0-9_.-]+", slug) or slug in (".", ".."):
        raise ValueError(f"Invalid slug: {slug}")
    report = f"{REPO_URL}/blob/main/resurrections/{slug}/analysis.md"
    return {
        "title": meta["title"],
        "repo": meta["repo"],
        "number": meta["issue_number"],
        "issue": external(meta["original_url"]),
        "report": report,
        "page": f"cases/{slug}/index.html" if sourced else report,
        "checked": ("Refresh failed · last known status" if meta.get("refresh_failed") else "Checked")
                   + " " + str(meta.get("checked_at") or meta["date"])[:10],
        "date": meta["date"],
        "opened": str(status.get("created_at", ""))[:10],
        "quiet": str(meta.get("abandoned_date", ""))[:10],
        "closed": str(status.get("closed_at", ""))[:10],
        "sourced": sourced,
        "pending": bool(meta.get("refresh_failed")),
        "open": status.get("state") == "open" and not meta.get("refresh_failed"),
        "status": "status pending" if meta.get("refresh_failed") else describe(status),
        # Archived summaries are unchecked model output, so the site does not repeat them.
        "why": meta["one_line_why"] if sourced else "",
        "demand": meta["impact_score"] if sourced else None,
        "poc": bool(meta.get("poc_validated")) if sourced else False,
        "tags": meta.get("technology_tags", []) if sourced else [],
    }


def write_case(out: Path, entry: dict[str, Any], meta: dict[str, Any]) -> str:
    template = Template((Path(TEMPLATES_FOLDER) / "case.html").read_text(encoding="utf-8"))
    path = out / entry["page"]
    path.parent.mkdir(parents=True, exist_ok=True)
    canonical = SITE_URL + entry["page"].removesuffix("index.html")
    evidence = []
    for item in meta.get("evidence", []):
        url = escape(external(item["url"]))
        evidence.append(
            f'<li>{escape(item["claim"])}<blockquote>{escape(item["quote"].replace("`", ""))}</blockquote>'
            f'<a href="{url}">{escape(item["label"])}</a></li>'
        )
    discussion = meta.get("discussion", {})
    api = meta.get("current_api")
    params = urlencode({"template": "correction.yml", "case": canonical, "title": f"Correction for {entry['repo']} #{entry['number']}"})
    fields = {k: escape(str(entry[k])) for k in ("repo", "number", "status", "checked", "date", "title", "issue", "report")}
    content = template.substitute(
        **fields, canonical=escape(canonical), summary=escape(entry["why"]),
        current=escape(discussion.get("why_2026_changes_it", "")), stalled=escape(discussion.get("why_it_died", "")),
        design=escape(discussion.get("modern_design", "")),
        api=f'<a href="{escape(external(api))}">Current API documentation</a>' if api else "",
        experiment=escape(meta.get("next_step") or "Reproduce the request in the latest release. Record the version, expected result and actual behavior, then check whether an existing workaround closes the gap."),
        evidence="".join(evidence), count=len(evidence), interest=int(entry["demand"]),
        basis=escape(" · ".join(f"{int(value):,} {key}" for key, value in meta.get("score_basis", {}).items())),
        correction=escape(f"{REPO_URL}/issues/new?{params}"),
        edited=" Rewritten by hand after review." if "edited_by_hand" in meta.get("quality_flags", []) else "",
    )
    path.write_text(content, encoding="utf-8")
    return canonical


def build_site(out: Path) -> int:
    metas = load_all_metas()
    out.mkdir(parents=True, exist_ok=True)
    (out / "metrics.js").write_bytes((Path(TEMPLATES_FOLDER) / "metrics.js").read_bytes())
    entries = []
    urls = [SITE_URL]
    for meta in metas:
        entry = site_entry(meta)
        entries.append(entry)
        if entry["sourced"]:
            urls.append(write_case(out, entry, meta))
    entries.sort(key=lambda e: (e["sourced"], e["date"]), reverse=True)
    active = [e for e in entries if e["sourced"] and e["open"]]
    feature = "<h2>No checked requests are currently open.</h2><p>Browse closed cases or include the archive below.</p>"
    if active:
        e = active[0]
        feature = (
            f'<p class="meta">Latest open case · {escape(e["repo"])} · {escape(e["date"])}</p>'
            f'<h2><a href="{escape(e["page"])}">{escape(e["title"])}</a></h2>'
            f'<p>{escape(e["why"])}</p><p class="meta">{escape(e["checked"])} · '
            f'<a href="{escape(e["issue"])}">Original issue #{int(e["number"])}</a></p>'
        )
    rows = "".join(
        f'<tr><td class="request"><a href="{escape(e["page"])}">{escape(e["title"])}</a></td>'
        f'<td>{escape(e["repo"])}</td><td>{escape(e["checked"])}</td></tr>' for e in active
    )
    values = {
        "SITE_URL": SITE_URL, "REPO_URL": REPO_URL, "FEATURE": feature, "ROWS": rows,
        "OPEN_COUNT": str(len(active)), "ARCHIVE_COUNT": str(sum(not e["sourced"] for e in entries)),
        "DATA": json.dumps(entries, ensure_ascii=False).replace("<", "\\u003c"),
    }
    template = (Path(TEMPLATES_FOLDER) / "site.html").read_text(encoding="utf-8")
    html = re.sub(r"\{\{(\w+)\}\}", lambda match: values[match[1]], template)
    (out / "index.html").write_text(html, encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")
    locations = "".join(f"<url><loc>{escape(url)}</loc></url>" for url in urls)
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locations}</urlset>\n',
        encoding="utf-8",
    )
    return len(entries)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("_site"))
    args = parser.parse_args()
    print(f"Built {build_site(args.out)} entries into {args.out}")
