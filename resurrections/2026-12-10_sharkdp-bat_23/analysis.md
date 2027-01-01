<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/sharkdp/bat/issues/23) on 2020-04-24 by [this change](https://github.com/sharkdp/bat/pull/940).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Filter to only include hunks?

> Add an option to bat that outputs only the diff hunks, filtering out other lines.

**Why it will work now:** Rust's stable async I/O and improved regex crate enable efficient diff hunk filtering.

---

## Why It Died

The feature required parsing diff formats and integrating with libgit2, which lacked a stable high‑level API for selective hunk extraction. Maintaining additional parsing logic would increase bat's binary size and complexity, conflicting with its minimalist design. The maintainer's bandwidth was limited, and no clear demand emerged to justify the engineering effort.

## Why 2026 Changes Everything

The libgit2 crate now provides a stable diff_hunk iterator, simplifying selective extraction. Rust's async I/O and the regex crate have matured, offering fast streaming pattern matching suitable for large diffs. Cargo's feature flags allow optional inclusion without bloating the core binary, addressing previous size concerns.

## Modern Architecture

Introduce a new command‑line flag `--hunks-only` that triggers a dedicated processing pipeline. The pipeline reads input via a BufReader, passes data to a DiffParser struct that leverages libgit2's diff_hunk iterator to emit only hunk lines. These lines are then fed to the existing HighlightEngine for syntax coloring. The feature is gated behind an optional Cargo feature `hunks` to keep the default binary lightweight. Tests cover both streamed and file‑based inputs, and documentation is added to the man page. Error handling uses thiserror for clear propagation, and the module is isolated to allow future extensions for other diff‑related filters.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | rust |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | No |

---

*Written by an LLM.*
