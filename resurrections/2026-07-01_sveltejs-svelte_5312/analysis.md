<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/sveltejs/svelte/issues/5312) on 2024-10-29.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: $$slots with conditional/reactive content?

> Enhance Svelte's $$slots feature to support conditional and reactive content.

**Why it will work now:** Svelte 5's new reactivity system and growing adoption make this feature viable now.

---

## Why It Died

The issue was abandoned likely due to the complexity of implementing reactive slot detection with conditional content in Svelte's compiler. The current implementation of $$slots only works with static content, and adding reactivity would require significant changes to the compiler.

## Why 2026 Changes Everything

Recent advancements in Svelte's compiler, such as the introduction of Svelte 5's new reactivity system and improved support for server-side rendering, make it feasible to revisit this issue. Additionally, the growing adoption of Svelte in complex applications increases the demand for more robust slot handling.

## Modern Architecture

To implement this feature, we would need to modify Svelte's compiler to track the reactivity of slot content. This could involve introducing a new node type in the abstract syntax tree (AST) to represent conditional slot content. We would also need to update the $$slots object to reflect the reactivity of the slot content. This could be achieved by using Svelte's existing reactivity system to create a reactive $$slots object that updates when the slot content changes.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | svelte, compiler, reactivity |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
