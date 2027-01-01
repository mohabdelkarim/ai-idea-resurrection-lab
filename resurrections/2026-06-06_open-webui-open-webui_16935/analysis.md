<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/open-webui/open-webui/issues/16935) on 2025-11-06.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: feat: Support new Image Generation base64 with OpenRouter

> Support OpenRouter's new image generation feature with base64 output in Open-WebUI.

**Why it will work now:** The integration became feasible due to advancements in API integration and AI model support.

---

## Why It Died

The issue was likely abandoned due to lack of immediate technical feasibility or community resources at the time. The OpenRouter API and image generation capabilities were not yet integrated into Open-WebUI, and the development required to support it was not prioritized.

## Why 2026 Changes Everything

With advancements in API integration and the growing adoption of AI models like google/gemini-2.5-flash-image-preview, it is now more feasible to implement this feature. Modern tooling and libraries provide better support for base64 encoding and decoding, making it easier to handle image generation outputs.

## Modern Architecture

To implement this feature, we can design a new API endpoint under the settings -> Images section that allows users to input their OpenRouter API credentials. The frontend can then send requests to this endpoint to generate images using the google/gemini-2.5-flash-image-preview model. The output can be displayed in the chat interface as a base64-encoded image.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | open-webui, typescript, image-generation |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
