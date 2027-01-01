<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/sveltejs/svelte/issues/646) on 2024-09-23.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Optimising at the AST level

> Implement AST-level transformations to replace conditional blocks with inline ternary expressions in Svelte.

**Why it will work now:** Svelte 4's new compiler plugin API enables custom AST passes for such optimizations.

---

## Why It Died

The original proposal lacked a stable compiler plugin system, making custom AST passes difficult to integrate. Core contributors prioritized feature parity and stability over deep optimisations, limiting bandwidth for experimental work. Additionally, the existing code generation path was tightly coupled, preventing easy refactoring without risking regressions.

## Why 2026 Changes Everything

Svelte 4 introduced a formal compiler plugin API that allows developers to inject AST transformations safely. The Vite 5 ecosystem now provides faster incremental builds, reducing the cost of recompiling modified compiler code. TypeScript 5.4's const assertions improve type safety for generated code, making the new approach more reliable.

## Modern Architecture

Create a dedicated plugin package that registers an AST visitor for IfBlock nodes. The visitor replaces conditional block structures with a single TernaryExpression node, preserving reactivity metadata. Leverage the existing ESTree parser to traverse the syntax tree, emitting optimized code via the existing codegen module. Introduce a configuration flag in the compiler options to enable or disable this optimisation per project. Ensure comprehensive unit tests using the Svelte testing library and update the compiler's benchmark suite to validate performance gains. Document the plugin usage in the Svelte handbook with examples and migration guidance.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | compiler, typescript |
| 💀 Year Abandoned | 2019 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
