"""Build the static site (one HTML page plus robots and sitemap) from meta files."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from config import REPO_URL, SITE_URL, TEMPLATES_FOLDER
from stats import is_sourced, load_all_metas
from upstream import describe


def site_entry(meta: dict[str, Any]) -> dict[str, Any]:
    status = meta.get("upstream") or {}
    sourced = is_sourced(meta)
    return {
        "title": meta["title"],
        "repo": meta["repo"],
        "number": meta["issue_number"],
        "issue": meta["original_url"],
        "page": f"{REPO_URL}/blob/main/resurrections/{meta['resurrection_slug']}/analysis.md",
        "date": meta["date"],
        "opened": str(status.get("created_at", ""))[:10],
        "quiet": str(meta.get("abandoned_date", ""))[:10],
        "closed": str(status.get("closed_at", ""))[:10],
        "sourced": sourced,
        "open": status.get("state") == "open",
        "status": describe(status),
        # Archived summaries are unchecked model output, so the site does not repeat them.
        "why": meta["one_line_why"] if sourced else "",
        "demand": meta["impact_score"] if sourced else None,
        "poc": bool(meta.get("poc_validated")) if sourced else False,
        "tags": meta.get("technology_tags", []) if sourced else [],
    }


def build_site(out: Path) -> int:
    entries = [site_entry(m) for m in load_all_metas()]
    entries.sort(key=lambda e: (e["sourced"], e["date"]), reverse=True)
    # "<" is escaped so that an issue title can never close the script element.
    payload = json.dumps(entries, ensure_ascii=False).replace("<", "\\u003c")
    html = (Path(TEMPLATES_FOLDER) / "site.html").read_text(encoding="utf-8")
    html = html.replace("{{SITE_URL}}", SITE_URL).replace("{{REPO_URL}}", REPO_URL).replace("{{DATA}}", payload)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{SITE_URL}</loc></url></urlset>\n",
        encoding="utf-8",
    )
    return len(entries)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("_site"))
    args = parser.parse_args()
    print(f"Built {build_site(args.out)} entries into {args.out}")
