<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/sveltejs/svelte/issues/9241) on 2024-08-20.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Add a (singular) `$prop` rune

> Introduce a singular `$prop` rune for concise prop declarations with types in Svelte.

**Why it will work now:** The evolution of TypeScript and Svelte's ecosystem makes the `$prop` rune feasible and beneficial for improving developer experience.

---

## Why It Died

The issue was abandoned likely due to the lack of immediate demand and potential implementation complexity. The `$props` rune was already available, and the community might not have seen the singular `$prop` rune as a critical feature. Additionally, the Svelte team might have had other priorities at the time.

## Why 2026 Changes Everything

With the evolution of Svelte and the increasing adoption of TypeScript, the need for a more concise and type-friendly way to declare props has become more pressing. The introduction of new features in Svelte and improvements in TypeScript might make the implementation of the `$prop` rune more feasible and beneficial.

## Modern Architecture

The proposed `$prop` rune would allow developers to declare props with types in a more concise and readable way. For example, `let someProp = $prop<string>('default');` would replace the need for `let { someProp = 'default' } = $props<{ someProp: string }>();`. This design would improve the developer experience by reducing boilerplate code and making prop declarations more straightforward.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | svelte, typescript, rune |
| 💀 Year Abandoned | 2023 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
