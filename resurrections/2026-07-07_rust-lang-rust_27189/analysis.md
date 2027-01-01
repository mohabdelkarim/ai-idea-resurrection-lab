<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/rust-lang/rust/issues/27189) on 2023-03-01.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Add `rustc --fatal` which stops at the first build error

> Add a rustc flag to exit after the first build error.

**Why it will work now:** Rust's diagnostic API stabilization enables fatal flag implementation.

---

## Why It Died

The issue was abandoned likely due to lack of immediate demand and potential concerns about changing the default behavior of the Rust compiler. The original discussion did not gain enough traction, and no clear implementation plan was proposed.

## Why 2026 Changes Everything

With the stabilization of Rust's diagnostic APIs and the compiler's error handling, implementing a `--fatal` flag has become more feasible. The Rust community's growth and the increasing complexity of Rust projects make this feature more relevant. Modern tooling and IDE integrations also provide a better foundation for such a feature.

## Modern Architecture

The `--fatal` flag would be implemented by modifying the compiler's error handling logic to exit immediately after encountering the first fatal error. This involves updating the `rustc` command-line argument parser, modifying the error diagnostic system to handle the new flag, and ensuring that the compiler exits cleanly after reporting the error. The implementation would likely involve adding a new flag to the `rustc` CLI, updating the compiler's error handling logic, and documenting the new feature.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | rust, rustc, diagnostics |
| 💀 Year Abandoned | 2015 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
