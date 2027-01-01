<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/vscode/issues/106132) on 2022-12-06.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Nested snippets

> Implementing nested snippets in VSCode would enhance code snippet reuse and complexity.

**Why it will work now:** Recent VSCode extension API advancements enable more flexible snippet management now.

---

## Why It Died

The feature request for nested snippets was labeled as out-of-scope, likely due to technical complexities and prioritization of other features. At the time, implementing nested snippets might have required significant changes to the existing snippet infrastructure. The lack of a clear solution and potential performance implications may have contributed to its abandonment. Additionally, the team might have been focused on other critical features and bug fixes.

## Why 2026 Changes Everything

Recent advancements in VSCode's extension API and snippet management, such as the introduction of more flexible snippet formats and improved extension development tools, make it more feasible to implement nested snippets. The growing demand for more complex and reusable code snippets in modern development workflows also supports revisiting this feature. Specifically, improvements in TypeScript and JavaScript support within VSCode could facilitate the implementation of nested snippets.

## Modern Architecture

To implement nested snippets, we could leverage VSCode's existing snippet API while introducing a recursive snippet parsing mechanism. This would involve creating a new snippet type that can reference other snippets, which would then be expanded dynamically. The implementation could utilize a stack-based approach to handle nested snippet expansions and avoid infinite loops. Additionally, we could introduce a configuration option to control the maximum depth of nested snippets to prevent performance issues.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | vscode, snippets, typescript |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
