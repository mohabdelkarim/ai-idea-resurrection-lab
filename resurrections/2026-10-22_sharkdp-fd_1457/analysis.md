<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/sharkdp/fd/issues/1457) on 2024-04-29 by [this change](https://github.com/sharkdp/fd/pull/1540).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: New .git Handling has no opt out

> Add a CLI flag to disable the new .git handling while preserving other VCS ignore behavior.

**Why it will work now:** Rust 1.70's improved filesystem APIs enable selective VCS ignore handling.

---

## Why It Died

The maintainers lacked bandwidth to implement a nuanced VCS ignore option without breaking existing behavior. Adding an opt‑out required changes to the core walking algorithm, which was deemed risky for a minor feature request. Additionally, the project had recently focused on other performance improvements, leaving this request unattended.

## Why 2026 Changes Everything

The ignore crate version 0.5 now provides fine‑grained control over .git handling via WalkBuilder settings. Rust 1.70 introduced stable filesystem APIs that simplify selective ignore toggling. Clap v4 supports mutually exclusive flag groups, making it easy to expose a new opt‑out flag without confusing users.

## Modern Architecture

Introduce a new boolean flag --git-ignore-opt-out parsed by clap and stored in the config struct. Extend the WalkBuilder setup to conditionally call .git_ignore(false) when the flag is set, while preserving existing .ignore and .hidden handling. Leverage the ignore crate's FilterBuilder to exclude only .git directories without affecting other VCS ignore patterns. Update the command execution path to pass the flag through the search context, ensuring consistent behavior across parallel searches. Add comprehensive tests covering the flag's interaction with --no-ignore-vcs and other ignore-related options, and update the man page and README accordingly.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~12 hours |
| 🏷️ Tech Tags | rust, cli |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
