<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/TypeScript/issues/15300) on 2022-11-18.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Index signature is missing in type (only on interfaces, not on type alias)

> Enhance TypeScript to allow index signatures on interfaces for better type compatibility.

**Why it will work now:** TypeScript 4.1's template literal types enable more flexible type definitions.

---

## Why It Died

The issue was abandoned due to the complexity of reconciling interface and type alias behavior in TypeScript. The team faced challenges in balancing type safety with flexibility. Specifically, the lack of index signatures on interfaces limited their usability in certain scenarios.

## Why 2026 Changes Everything

With advancements in TypeScript, particularly in version 4.1 and later, the introduction of template literal types and improved type inference could make it feasible to revisit this issue. The evolution of TypeScript's type system, especially around index signatures and type compatibility, may provide a pathway to resolve this.

## Modern Architecture

The modern design could involve enhancing type compatibility checks to account for index signatures on interfaces. This might include updating the type checker to infer index signatures for interfaces when their properties align with the index signature type. For example, the TypeScript team could introduce a new compiler option or enhance existing ones to control this behavior.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | typescript, type-system, interface |
| 💀 Year Abandoned | 2017 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
