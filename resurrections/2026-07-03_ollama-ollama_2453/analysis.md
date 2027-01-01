<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/ollama/ollama/issues/2453) on 2026-07-02.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Add support for older AMD GPU gfx803, gfx802, gfx805 (e.g. Radeon RX 580, FirePro W7100)

> Support for older AMD GPUs like gfx803, gfx802, and gfx805 is proposed for ollama.

**Why it will work now:** Recent ROCm library updates enable potential support for older AMD GPUs.

---

## Why It Died

The issue was abandoned likely due to the official ROCm support for older AMD GPUs like gfx803, gfx802, and gfx805 being discontinued. The maintainers might have considered it out of scope or not feasible with the current technology stack.

## Why 2026 Changes Everything

Recent advancements in the ROCm ecosystem and potential workarounds found by other projects could make it feasible to support older AMD GPUs again. Specifically, the development of more flexible and backwards-compatible ROCm libraries and drivers might enable this support.

## Modern Architecture

To add support for older AMD GPUs, we could utilize a modular design for the ROCm integration, allowing for easier swaps of different library versions. This could involve creating a compatibility layer that detects the GPU model and loads the appropriate library. The implementation would require modifying the existing ROCm-related code to accommodate these changes.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | ollama, rocm, amd |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
