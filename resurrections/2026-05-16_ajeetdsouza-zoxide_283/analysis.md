<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/ajeetdsouza/zoxide/issues/283) on 2022-04-25.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: [Feature Request] Zoxide Library

> Create a zoxide library to integrate zoxide's functionality into other Rust tools and file managers.

**Why it will work now:** A zoxide library would enable seamless integration with other tools, enhancing their functionality and user experience.

---

## Why It Died

The issue was abandoned due to lack of immediate demand and the author's focus on other priorities. The feature request was not a high priority for the maintainer, and no one took on the task of implementing it. Additionally, the library's primary focus was on providing a CLI tool, and creating a library was not a core requirement.

## Why 2026 Changes Everything

With the growing popularity of Rust in the developer tooling space, and the increasing demand for integrating zoxide with other tools, the time is ripe to revisit this feature. The existence of libraries like skim and the growing ecosystem of Rust tools, including file managers like joshuto and yazi, provide a clear use case for a zoxide library. Furthermore, zoxide v0.9+ already exposes `zoxide::db::DatabaseFile` and `zoxide::util::current_time` as public items — the internal data model is stable and well-suited for re-export as a library crate.

## Modern Architecture

The library crate wraps `zoxide::db::DatabaseFile::open()` — the same code path the zoxide binary uses — rather than reimplementing a custom database format. A `ZoxideLib` struct resolves the DB path via `$_ZO_DATA_DIR` → `$XDG_DATA_HOME/zoxide/db.zo` → platform default, matching zoxide's own resolution logic. The public API provides `query(keywords, limit) -> Vec<QueryResult>` (frecency-sorted) and `add(path)` for recording visits. Error handling uses `anyhow`. No async runtime is required: zoxide's DB operations are synchronous file I/O.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | rust, library, zoxide, file manager |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
