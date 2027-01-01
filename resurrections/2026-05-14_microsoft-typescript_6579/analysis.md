<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/microsoft/TypeScript/issues/6579) on 2020-10-19.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Suggestion: Regex-validated string type

> A regex-validated string type would allow TypeScript developers to enforce string patterns at compile-time.

**Why it will work now:** This feature would succeed now due to TypeScript's improved type system capabilities and the growing demand for more precise type.

---

## Why It Died

The issue did not gain enough traction and was labeled as 'Needs Proposal' without a concrete implementation or specification.

## Why 2026 Changes Everything

With the advancements in TypeScript's type system, such as template literal types and the introduction of more expressive type constructs, this feature has become more feasible and relevant.

## Modern Architecture

The feature could be designed using a combination of template literal types and a type-level regex API. A possible implementation could involve introducing a new type construct, `RegexString<TRegex extends string>`, which uses type-level manipulation to validate strings against the provided regex pattern. This could leverage existing work on type-level string manipulation and regex validation.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | typescript, type system, regex, string validation |
| 💀 Year Abandoned | 2016 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
