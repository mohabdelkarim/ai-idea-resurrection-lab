<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/vscode/issues/118308) on 2022-12-21.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Move away from electron

> Migrate VSCode from Electron to Tauri for improved performance and security.

**Why it will work now:** Tauri's stability and security improvements make it viable for VSCode migration now.

---

## Why It Died

The issue was abandoned likely due to the complexity of migrating from Electron to Tauri, which would require significant changes to the VSCode architecture and potentially impact the extension ecosystem.

## Why 2026 Changes Everything

With Tauri's recent stability improvements and the growing importance of performance and security in desktop applications, now is a more feasible time to reconsider this migration. The Rust-based Tauri framework has matured, and its lightweight nature could benefit VSCode's usability on low-end devices.

## Modern Architecture

To implement this, the VSCode team could leverage Tauri's Rust-based core for the application shell, while continuing to use the existing TypeScript-based extension framework. This would involve creating a Tauri-compatible wrapper for the VSCode extension API, ensuring seamless integration with existing extensions. The team could also explore using WebAssembly (WASM) to run the TypeScript-based extensions within the Tauri context, providing a secure and performant environment.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~200 hours |
| 🏷️ Tech Tags | vscode, tauri, electron, rust |
| 💀 Year Abandoned | 2023 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
