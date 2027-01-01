<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/TypeScript/issues/15480) on 2023-07-07.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Suggestion: Range as Number type

> Introduce a range type in TypeScript to allow defining a range of numbers as a type.

**Why it will work now:** The range type would enhance the expressiveness and flexibility of TypeScript's type system, making it easier to define and work.

---

## Why It Died

The issue failed to gain traction due to limited discussion and lack of clear implementation plan. TypeScript's type system was still evolving at the time, and the proposal required significant changes. The suggestion was not prioritized among other feature requests.

## Why 2026 Changes Everything

With the advancements in TypeScript's type system, such as template literal types and more efficient type checking, implementing range types becomes more feasible. The introduction of new features like auto-completion and type inference in IDEs also makes this feature more appealing. Additionally, the growing popularity of TypeScript in large-scale applications increases the demand for more expressive and flexible type definitions.

## Modern Architecture

The modern design could involve introducing a new type operator, such as `Range<T>`, which could be used to define ranges of numbers. This could be implemented using a combination of type inference and type checking. For example, `type TTerminalColors = Range<0, 15>;`. The design could also involve integrating this feature with existing type guards and type checking mechanisms.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | typescript, type system, range type |
| 💀 Year Abandoned | 2017 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
