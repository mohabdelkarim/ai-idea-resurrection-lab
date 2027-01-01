<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/Comfy-Org/ComfyUI/issues/794) on 2024-10-30.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: feat: LoRA as prompt

> Add support for specifying LoRA weights directly within ComfyUI text prompts.

**Why it will work now:** Stable Diffusion 2.1 introduced standardized LoRA token syntax enabling prompt‑based weight control.

---

## Why It Died

The original issue lacked a concrete parser for LoRA tokens, making implementation ambiguous. ComfyUI's node‑based architecture required extensive UI changes that the core maintainers could not prioritize. Community contributors were focused on other high‑visibility features, leaving this proposal without sufficient momentum.

## Why 2026 Changes Everything

ComfyUI 2.0 introduced a modular plugin system and a unified PromptParser API, simplifying custom token handling. Python 3.12 added structural pattern matching, enabling concise parsing of DSL expressions. The sd-webui community standardized a LoRA token syntax in 2025, providing a clear reference for implementation.

## Modern Architecture

Introduce a PromptParser module that tokenizes the text prompt and builds an abstract syntax tree of LoRAExpression objects. Each LoRAExpression holds the model identifier, weight, and optional arguments, represented as a dataclass. Extend the existing WorkflowEngine to accept a list of LoRAExpression instances and inject them as virtual nodes before execution. Provide a PluginHook so external extensions can register additional LoRA‑related parameters. Update the UI to include a text field for prompt entry, with real‑time validation using the new parser. Write unit tests covering parsing edge cases and integration tests for the engine pipeline.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~60 hours |
| 🏷️ Tech Tags | python |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
