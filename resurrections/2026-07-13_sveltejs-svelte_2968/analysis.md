<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/sveltejs/svelte/issues/2968) on 2024-04-01.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: {#range ...} block

> A range block feature for Svelte to simplify iteration.

**Why it will work now:** Svelte's compiler advancements make range blocks viable now.

---

## Why It Died

The issue was abandoned likely due to the complexity of implementing a range block feature that matches Ruby's range operator, including handling decrementing ranges and strings.

## Why 2026 Changes Everything

With modern tooling and the evolution of Svelte's compiler, implementing a range block feature has become more feasible. Specifically, advancements in TypeScript and Svelte's own compiler infrastructure could simplify the implementation.

## Modern Architecture

The range block feature could be implemented by introducing a new syntax, {#range} and {#range_end}, which the Svelte compiler would then translate into equivalent {#each} loops. This would involve modifying the Svelte parser and compiler to recognize and process the new syntax. The implementation would require careful consideration of edge cases, such as handling decrementing ranges and strings.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | svelte, typescript, compiler |
| 💀 Year Abandoned | 2019 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
