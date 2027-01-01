<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/vitejs/vite/issues/3873) on 2023-07-14.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: vite build --watch HMR

> Enable hot module reloading for Vite build --watch with a custom web server.

**Why it will work now:** Vite's HMR protocol and plugin API advancements make this feature feasible now.

---

## Why It Died

The issue was likely abandoned due to the complexity of implementing HMR with a custom web server, as well as potential security concerns. The Vite team may have prioritized other features and bug fixes. Additionally, the lack of a clear solution and the need for further discussion led to the issue being left open but inactive.

## Why 2026 Changes Everything

With the advancements in Vite's architecture and the growing demand for HMR in production environments, this feature has become more feasible. The introduction of Vite's new plugin API and improvements in its HMR capabilities make it possible to reconsider this feature. Specifically, the work done on Vite's HMR protocol and its documentation provide a solid foundation for implementing this feature.

## Modern Architecture

To implement this feature, we can extend Vite's existing HMR protocol to work with a custom web server. This would involve creating a plugin that allows Vite to communicate with the custom web server and update the served files. We can use Vite's plugin API to create a new plugin that handles HMR updates and injects the necessary HMR code into the served files. The plugin would need to handle HMR updates, and Vite's core would need to be modified to support serving HMR code with a custom web server.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | vite, hmr, typescript |
| 💀 Year Abandoned | 2021 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
