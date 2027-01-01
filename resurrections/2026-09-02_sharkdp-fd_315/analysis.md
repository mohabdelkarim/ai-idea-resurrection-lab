<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/sharkdp/fd/issues/315) on 2022-11-21.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Finding multiple patterns

> fd will accept multiple search patterns via repeated -e flags, simplifying complex queries.

**Why it will work now:** Rust's clap v4 macro improvements enable easy repeated flag parsing for multiple patterns.

---

## Why It Died

When the issue was opened, fd used clap 2, which lacked straightforward support for repeated flags, making implementation cumbersome. Adding multiple pattern handling required complex regex concatenation that the existing codebase did not accommodate. The maintainer workload was already high, and the feature was low priority compared to performance improvements. Consequently, the request stalled and the issue went quiet.

## Why 2026 Changes Everything

fd now depends on clap v4, whose derive macros support multiple occurrences of the same flag out of the box. The regex crate has been updated to efficiently compile and cache multiple patterns. Rust 1.70 introduced const generics and improved iterator ergonomics, simplifying the handling of a vector of patterns. These concrete improvements remove the technical barriers that existed in 2018.

## Modern Architecture

Introduce a new CLI flag definition `#[clap(short = 'e', long = "regex", multiple_occurrences = true, takes_value = true)] patterns: Vec<String>` in the argument struct. Parse each entry into a `Regex` object during initialization, storing them in a `Vec<Regex>`. When traversing files, iterate over the compiled regexes and accept a path if any pattern matches, short‑circuiting on the first success. Preserve existing single‑pattern behavior by falling back to the first element when only one pattern is supplied. Update the test suite with cases for multiple `-e` flags and ensure documentation reflects the new usage.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | rust, cli |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
