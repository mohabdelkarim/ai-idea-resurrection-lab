<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/huggingface/transformers/issues/24272) on 2026-07-16.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Finetuning Whisper with prompts

> Implement finetuning for Whisper using prompts in Hugging Face Transformers.

**Why it will work now:** The Hugging Face Transformers library now supports more flexible training APIs, making prompt-based fine-tuning for Whisper feasible.

---

## Why It Died

The issue was abandoned due to lack of clear implementation details and potentially limited community bandwidth to develop a comprehensive solution for finetuning Whisper with prompts.

## Why 2026 Changes Everything

Recent advancements in the Hugging Face Transformers library, particularly with the introduction of more flexible training APIs and improved support for customizable model fine-tuning, make this feature more feasible. The growing adoption of Whisper for various transcription tasks also increases the demand for such a feature.

## Modern Architecture

To implement finetuning Whisper with prompts, we can leverage the existing `Trainer` API in Hugging Face Transformers, modifying it to incorporate prompts into the model's forward pass. This would involve creating a custom dataset class that includes prompts and adapting the model's configuration to accommodate prompt-based fine-tuning. The solution could utilize existing techniques for prefix-tuning or prompt-based learning.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | transformers, whisper, fine-tuning |
| 💀 Year Abandoned | 2023 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
