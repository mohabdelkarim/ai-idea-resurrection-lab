<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/golang/go/issues/37739) on 2026-04-08.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: proposal: spec: lazy values

> Introduce a lazy value mechanism to delay evaluation of expressions until their values are needed.

**Why it will work now:** The introduction of Go 1.22's generics enables simpler implementation of lazy values, making it feasible now.

---

## Why It Died

The proposal for lazy values in Go did not gain enough traction due to the verbosity of the suggested implementation and the lack of a clear use case that couldn't be addressed with existing language features.

## Why 2026 Changes Everything

With the introduction of Go 1.22's generics and the growing use of functional programming patterns in Go, there's renewed interest in lazy evaluation. Additionally, the development of Go's error handling and the potential for lazy logging could benefit from this feature.

## Modern Architecture

Implementing lazy values in Go could involve creating a new type, 'Lazy[T any]', which wraps a function that returns T. This type could have methods like 'Value() T' to evaluate the function and return the result, and 'IsEvaluated() bool' to check if the value has been computed. The 'Value()' method would use a mutex to ensure thread safety. This design would allow lazy evaluation of expensive operations while avoiding unnecessary computations.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | go, lazy-evaluation, generics |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
