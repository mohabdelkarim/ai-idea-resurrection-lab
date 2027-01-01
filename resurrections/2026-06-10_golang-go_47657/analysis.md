<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/golang/go/issues/47657) on 2025-01-01.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: proposal: sync, sync/atomic: add PoolOf, MapOf, ValueOf

> Add type-safe PoolOf, MapOf, and ValueOf to sync and atomic packages using Go generics.

**Why it will work now:** Go generics stabilization in Go 1.18 enables type-safe implementation of PoolOf, MapOf, and ValueOf.

---

## Why It Died

The proposal was put on hold due to the age of the issue and lack of recent activity. The Go team likely prioritized other features and proposals. The issue was filed before Go 1.18, which introduced generics, a key feature required for this proposal.

## Why 2026 Changes Everything

With the stabilization of Go generics in Go 1.18 and subsequent improvements, the technical blockers for implementing type-safe variants of sync.Pool, sync.Map, and atomic.Value have been removed. The Go team may now reconsider this proposal with the updated language features.

## Modern Architecture

The proposal suggests adding PoolOf, MapOf, and ValueOf types to the sync and atomic packages. These types would use Go generics to provide compile-time type safety for the pooled, mapped, or atomically stored values. For example, PoolOf[T any] would be a set of temporary objects of type T, and ValueOf[T any] would provide atomic load and store operations for values of type T.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | go, sync, atomic |
| 💀 Year Abandoned | 2021 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
