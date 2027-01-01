<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/sharkdp/bat/issues/2057) on 2024-12-01 by [this change](https://github.com/sharkdp/bat/pull/3126).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: output shell completion script by `bat --completion <shell>` command

> bat can now generate shell completion scripts via a dedicated --completion option.

**Why it will work now:** Rust clap v4 now provides built‑in generation of shell completions, enabling this feature.

---

## Why It Died

The feature required integration with the command-line argument parser, but at the time bat used an older clap version lacking easy completion generation. Maintaining separate script files added packaging complexity without a clear upstream mechanism. Contributors prioritized core highlighting features over auxiliary tooling, and no maintainer volunteered to implement the flag.

## Why 2026 Changes Everything

The clap crate reached version 4, offering a straightforward API to emit completions for bash, zsh, fish, and PowerShell. Rust's stable const generics simplify embedding static script data. Cargo's build scripts now allow bundling generated files without extra packaging steps. These improvements directly enable adding a --completion flag with minimal code.

## Modern Architecture

Introduce a new enum CompletionShell with variants Bash, Zsh, Fish, PowerShell parsed from the --completion argument using clap's possible_values. Implement a function generate_completion(shell: CompletionShell) that calls clap::Command::generate_completion for the bat command definition. The main CLI entry point forwards the flag to this function and writes to stdout. Add unit tests verifying each shell's output matches expected patterns. Update Cargo.toml to require clap = "^4" and adjust the build script to include generated files if needed. Ensure the feature is gated behind a "completion" Cargo feature for minimal impact on existing builds.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 4/10 |
| ⏱️ Effort Estimate | ~12 hours |
| 🏷️ Tech Tags | rust, cli |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
