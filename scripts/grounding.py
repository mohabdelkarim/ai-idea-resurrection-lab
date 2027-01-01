"""Evidence collection and deterministic grounding checks.

The model only sees numbered sources fetched from GitHub. Every citation must
quote its source verbatim, and technologies or versions that appear in no
source are rejected. This does not prove an analysis right, but it stops
invented stacks (for example proposing Prisma for a FastAPI project).
"""
from __future__ import annotations

import base64
import json
import logging
import re
from dataclasses import dataclass
from typing import Any

import requests

from upstream import fetch_linked_prs

LOGGER = logging.getLogger(__name__)
API = "https://api.github.com"
MANIFESTS = ("package.json", "pyproject.toml", "requirements.txt", "go.mod", "Cargo.toml")
MANIFEST_MAX_CHARS = 1300
BODY_MAX_CHARS = 1500
COMMENT_MAX_CHARS = 450
MAX_COMMENTS = 6
MAX_INSIDER_COMMENTS = 4
INSIDER_ROLES = ("OWNER", "MEMBER", "COLLABORATOR", "CONTRIBUTOR")
MAX_LINKED_PRS = 12
MAX_REFERENCED = 2
MIN_QUOTE_CHARS = 12
MIN_CITATIONS = 2


_ISSUE_URL = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)/issues/(\d+)")


def referenced_issues(texts: list[str], repo: str, number: int, token: str) -> list[int]:
    """Issues of this repository linked from the thread, latest first, without the issue itself.

    Links are compared by repository id, so ones that predate a rename still count,
    while the same number in another project never does.
    """
    ids: dict[str, Any] = {}

    def repo_id(name: str) -> Any:
        if name not in ids:
            ids[name] = (_get(f"/repos/{name}", token) or {}).get("id")
        return ids[name]

    current = repo.lower()
    found: list[int] = []
    links = [link for text in texts for link in _ISSUE_URL.findall(str(text))]
    for name, linked in reversed(links):
        name, linked = name.lower(), int(linked)
        if linked == number or linked in found:
            continue
        if name == current or (repo_id(name) is not None and repo_id(name) == repo_id(current)):
            found.append(linked)
            if len(found) == MAX_REFERENCED:
                break
    return found


def _referenced_source(repo: str, number: int, index: int, token: str) -> Source | None:
    issue = _get(f"/repos/{repo}/issues/{number}", token)
    if not isinstance(issue, dict) or "pull_request" in issue:
        return None
    comments = _get(f"/repos/{repo}/issues/{number}/comments", token, {"per_page": 100}) or []
    insiders = [c for c in comments if c.get("author_association") in ("MEMBER", "OWNER", "COLLABORATOR")]
    lines = [f"{issue.get('title', '')} [{issue.get('state')} {issue.get('state_reason') or ''}]",
             str(issue.get("body") or "")[:COMMENT_MAX_CHARS]]
    lines += [f"{c['user']['login']}: {str(c.get('body') or '')[:COMMENT_MAX_CHARS]}" for c in insiders[:2]]
    links = tuple((str(c.get("body") or ""), c["html_url"]) for c in insiders[:2] if c.get("html_url"))
    return Source(f"REF{index}", f"Issue #{number} linked from the thread", str(issue.get("html_url") or ""),
                  "\n".join(lines), links)


@dataclass(frozen=True)
class Source:
    id: str
    label: str
    url: str
    text: str
    links: tuple[tuple[str, str], ...] = ()


# Names a model likes to reach for. Matching is case-sensitive where the lower
# case form is an ordinary English word.
_TECH = re.compile(
    r"(?<![\w-])(Next\.js|NextAuth(?:\.js)?|Prisma|React Native|React|Vue|Angular|Svelte(?:Kit)?|"
    r"Solid\.js|HTMX|htmx|Django|Flask|FastAPI|Pydantic|SQLAlchemy|LangChain|LlamaIndex|"
    r"Express|NestJS|Fastify|tRPC|GraphQL|gRPC|Redux|Zustand|Tailwind|Electron|Tauri|"
    r"Tokio|tokio|Rayon|rayon|Serde|serde|clap|anyhow|Kubernetes|Docker|Terraform|Helm|Redis|"
    r"PostgreSQL|Postgres|MongoDB|SQLite|Kafka|RabbitMQ|Celery|Elasticsearch|"
    r"WebAssembly|WASM|WebGPU|WebRTC|PyTorch|TensorFlow|JAX|ONNX|OpenTelemetry|"
    r"Jest|Vitest|Playwright|Cypress|webpack|Vite|esbuild|Turbopack|Rollup|Babel|Bun|Deno|"
    r"tree-sitter|OAuth|OpenAI|Ollama|Zod|zod)(?![\w-])"
)
_VERSION = re.compile(r"(?<![\w.])v?(\d+\.\d+(?:\.\d+)?)(?![\w%]|\.\d)")
_NAMED_MAJOR = re.compile(
    r"\b(React|Angular|Vue|Svelte|Next\.js|Node(?:\.js)?|TypeScript|Prisma|Django|Rust|Java|Swift)"
    r"\s+v?(\d+)\b"
)


def _headers(token: str) -> dict[str, str]:
    return {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def _get(path: str, token: str, params: dict[str, Any] | None = None) -> Any:
    try:
        response = requests.get(f"{API}{path}", headers=_headers(token), params=params, timeout=20)
    except requests.RequestException as error:
        LOGGER.warning("[Grounding] %s: %s", path, error)
        return None
    return response.json() if response.status_code == 200 else None


def _compact_manifest(name: str, text: str) -> str:
    """Keep dependency information; package.json files are mostly scripts."""
    if name == "package.json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return text[:MANIFEST_MAX_CHARS]
        deps = {**(data.get("dependencies") or {}), **(data.get("devDependencies") or {})}
        text = "\n".join(f"{key} {value}" for key, value in deps.items())
    elif name == "pyproject.toml" and "dependencies" in text:
        text = text[text.index("dependencies") :]
    elif name == "Cargo.toml" and "[dependencies]" in text:
        text = text[text.index("[dependencies]") :]
    return text[:MANIFEST_MAX_CHARS]


def _pick_comments(comments: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Most-supported, latest and project-side comments, in chronological order."""
    human = [c for c in comments if (c.get("user") or {}).get("type") != "Bot" and str(c.get("body") or "").strip()]
    top = sorted(human, key=lambda c: -int((c.get("reactions") or {}).get("total_count", 0)))
    chosen = {id(c) for c in top[: MAX_COMMENTS // 2] + human[-(MAX_COMMENTS // 2) :]}
    # "It already shipped" and "we will not do this" usually come from the project and collect few reactions.
    insiders = [c for c in human if c.get("author_association") in INSIDER_ROLES]
    chosen |= {id(c) for c in insiders[-MAX_INSIDER_COMMENTS:]}
    return [c for c in human if id(c) in chosen]


def collect_sources(issue: dict[str, Any], token: str) -> tuple[list[Source], int]:
    """Return numbered sources for one issue and the repository star count."""
    repo = str(issue["repo"])
    number = int(issue["issue_number"])
    issue_url = str(issue.get("html_url") or f"https://github.com/{repo}/issues/{number}")
    author = issue.get("author_login", "unknown")
    author_role = issue.get("author_role", "unknown")
    sources = [
        Source("ISSUE", f"Original issue by {author} ({author_role})", issue_url,
               f"{issue.get('title', '')}\n{str(issue.get('body') or '')[:BODY_MAX_CHARS]}")
    ]

    # Comments are oldest-first, so the most recent discussion is on the last page.
    last_page = max(1, -(-int(issue.get("comments") or 0) // 100))
    comments: list[dict[str, Any]] = []
    for page in dict.fromkeys((1, last_page)):
        batch = _get(f"/repos/{repo}/issues/{number}/comments", token, {"per_page": 100, "page": page})
        if not isinstance(batch, list) or (not batch and issue.get("comments")):
            raise RuntimeError(f"Incomplete comment snapshot for {repo}#{number}")
        comments.extend(batch)
    picked = _pick_comments(comments)
    for index, comment in enumerate(picked, start=1):
        author = (comment.get("user") or {}).get("login", "unknown")
        role = str(comment.get("author_association") or "").lower()
        date = str(comment.get("created_at") or "")[:10]
        sources.append(
            Source(f"C{index}", f"Comment by {author} ({role}, {date})", str(comment.get("html_url") or issue_url),
                   str(comment["body"]).strip()[:COMMENT_MAX_CHARS])
        )

    # Discussions often move to another issue; without it the analysis misses what happened.
    texts = [str(c.get("body") or "") for c in comments]
    for index, ref in enumerate(referenced_issues(texts, repo, number, token), start=1):
        source = _referenced_source(repo, ref, index, token)
        if source:
            sources.append(source)

    total = int(issue.get("comments") or 0)
    if total > len(picked):
        sources.append(Source("NOTE", "Coverage", issue_url, f"Only {len(picked)} of {total} comments are shown."))
    merged = fetch_linked_prs(repo, number, token)[-MAX_LINKED_PRS:]
    if merged:
        lines = "\n".join(f"{pr['merged_at']}: {pr['title'][:140]}" for pr in merged)
        links = tuple((line, pr["url"]) for line, pr in zip(lines.splitlines(), merged))
        sources.append(Source("PRS", "Merged pull requests that mention the issue", issue_url, lines, links))

    info = _get(f"/repos/{repo}", token) or {}
    if not info:
        raise RuntimeError(f"Could not read repository facts for {repo}")
    languages = _get(f"/repos/{repo}/languages", token) or {}
    release = _get(f"/repos/{repo}/releases/latest", token) or {}
    facts = [f"Description: {info.get('description') or ''}", f"Languages: {', '.join(list(languages)[:6])}"]
    if release.get("tag_name"):
        facts.append(f"Latest release: {release['tag_name']} ({str(release.get('published_at') or '')[:10]})")
    sources.append(Source("REPO", "Repository facts", f"https://github.com/{repo}", "\n".join(facts)))

    for name in MANIFESTS:
        payload = _get(f"/repos/{repo}/contents/{name}", token)
        if isinstance(payload, dict) and payload.get("content"):
            text = base64.b64decode(payload["content"]).decode("utf-8", errors="replace")
            sources.append(
                Source(name, f"Dependencies ({name})", str(payload.get("html_url") or ""), _compact_manifest(name, text))
            )
    return sources, int(info.get("stargazers_count") or 0)


def render_sources(sources: list[Source]) -> str:
    return "\n\n".join(f"[{s.id}] {s.label}\n\"\"\"\n{s.text}\n\"\"\"" for s in sources)


def _normalise(text: str) -> str:
    table = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                           "\u2010": "-", "\u2011": "-", "\u2013": "-", "\u2014": "-", "\u00a0": " ", "\u202f": " "})
    text = str(text).translate(table).lower()
    return re.sub(r"\s+", " ", re.sub(r"[`*_]", "", text)).strip()


def verified_citations(raw: Any, sources: list[Source]) -> list[dict[str, str]]:
    """Keep only citations whose quote really occurs in the cited source."""
    by_id = {source.id: source for source in sources}
    kept: list[dict[str, str]] = []
    seen: set[str] = set()
    for item in raw if isinstance(raw, list) else []:
        if not isinstance(item, dict):
            continue
        source = by_id.get(str(item.get("source", "")).strip("[] "))
        claim = " ".join(str(item.get("claim", "")).split())
        quote = " ".join(str(item.get("quote", "")).split())
        key = _normalise(quote).strip(" .")
        if (source is None or source.id == "NOTE" or not claim or key in seen
                or len(key) < MIN_QUOTE_CHARS or sum(c.isalnum() for c in key) < 6):
            continue
        if re.search(r"\bmaintainers?\b", claim, re.IGNORECASE) and "(none" in source.label:
            continue
        if key in _normalise(source.text):
            seen.add(key)
            url = next((url for text, url in source.links if key in _normalise(text)), source.url)
            kept.append({"claim": claim, "quote": quote, "label": source.label, "url": url})
    return kept


def ungrounded_terms(text: str, sources: list[Source]) -> list[str]:
    """Technologies and version numbers in *text* that no source mentions."""
    corpus = _normalise(" ".join(f"{s.label} {s.text}" for s in sources))
    text = str(text).replace("\u2011", "-").replace("\u202f", " ").replace("\u00a0", " ")
    found: list[str] = []
    for name in _TECH.findall(text):
        root = name.lower().removesuffix(".js")
        if not re.search(rf"(?<![a-z0-9]){re.escape(root)}(?![a-z0-9])", corpus):
            found.append(name)
    found += [v for v in _VERSION.findall(text) if v not in corpus]
    for name, major in _NAMED_MAJOR.findall(text):
        root = re.escape(name.lower().removesuffix(".js"))
        if not re.search(rf"{root}\S*\s*\D{{0,4}}{major}(?!\d)", corpus):
            found.append(f"{name} {major}")
    return list(dict.fromkeys(found))
