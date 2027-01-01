<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/golang/go/issues/34174) on 2023-04-12.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: proposal: Go 2: string interpolation

> The proposal aims to add string interpolation to Go, enhancing type safety and performance in string formatting.

**Why it will work now:** String interpolation would succeed now due to Go's growing ecosystem and demand for more expressive and type-safe string formatting.

---

## Why It Died

The proposal for Go 2 string interpolation did not gain enough traction due to compatibility concerns, complexity of implementation, and limited formatting methods supported.

## Why 2026 Changes Everything

With the evolution of Go's ecosystem, particularly with the introduction of Go 1.19's generics and improved error handling, the landscape for string interpolation has changed. Tools like Go's own fmt package and external libraries have shown the demand for expressive string formatting.

## Modern Architecture

The modern design could involve using a syntax similar to $variable or {variable} for interpolation, with support for formatting options. This could be achieved through a new package in the Go standard library or enhancements to the fmt package, leveraging Go's generics for type-safe formatting.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | go, string interpolation, type safety, fmt package |
| 💀 Year Abandoned | 2019 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
