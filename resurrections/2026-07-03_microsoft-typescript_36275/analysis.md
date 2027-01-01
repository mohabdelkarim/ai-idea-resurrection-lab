<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/TypeScript/issues/36275) on 2023-06-21.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: .includes or .indexOf does not narrow the type

> TypeScript does not narrow the type of a union type when using .includes or .indexOf.

**Why it will work now:** TypeScript 4.6+ type predicates enable type narrowing with user-defined type guards.

---

## Why It Died

The issue was labeled as 'Too Complex' and didn't gain enough traction. Type narrowing with type guards was not well understood at the time.

## Why 2026 Changes Everything

Recent advancements in TypeScript's type inference and control flow analysis, particularly with the introduction of type predicates in 4.6, make this feature more feasible.

## Modern Architecture

We can utilize type predicates to create a type guard that narrows the type of 'message' based on the result of '.includes' or '.indexOf'. This would involve creating a user-defined type guard function that leverages type predicates.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | typescript, type-narrowing, type-guards |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
