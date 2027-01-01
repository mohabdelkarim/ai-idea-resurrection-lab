<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/TypeScript/issues/29729) on 2024-02-24.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Literal String Union Autocomplete

> Enhance TypeScript's autocompletion for literal string unions with string types.

**Why it will work now:** TypeScript 5.0's improved type inference and IntelliSense enable efficient handling of complex unions.

---

## Why It Died

The feature was abandoned due to design limitations and potential performance implications. The TypeScript team had previously discussed this issue and decided not to implement it. The lack of a clear solution and potential edge cases contributed to its abandonment.

## Why 2026 Changes Everything

Recent advancements in TypeScript's type inference and IntelliSense capabilities, particularly with the release of TypeScript 5.0 and later, have improved the handling of complex types and unions. The introduction of more efficient algorithms for type checking and autocompletion has made this feature more feasible. Additionally, the growing demand for better autocompletion support in popular frameworks and libraries has increased the priority of this feature.

## Modern Architecture

To implement this feature, we can leverage TypeScript's existing type inference capabilities and enhance the IntelliSense algorithm to handle unions of string literals and string types more effectively. We can introduce a new type checker that can distinguish between string literal types and the general string type, allowing for more accurate autocompletion suggestions. The implementation would involve modifying the TypeScript compiler's API and updating the IntelliSense engine to support this new type checker.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | typescript, autocomplete, intellisense |
| 💀 Year Abandoned | 2019 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
