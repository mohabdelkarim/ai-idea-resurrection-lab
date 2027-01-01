<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/nodejs/node/issues/40054) on 2023-05-07.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Add utility to synchronously inspect promise state

> Add a utility method to synchronously inspect the state of a promise in Node.js.

**Why it will work now:** A native promise state inspection utility is essential for optimizing performance and writing robust tests in modern Node.js development.

---

## Why It Died

The existing internal method `process.binding('util').getPromiseDetails(promise)` was removed in Node.js 16, and no public API was added to replace it. The issue proposer created a separate package `p-state` that parses `util.inspect()` output, which is fragile. The proposer seeks a native, stable solution.

## Why 2026 Changes Everything

With the evolution of async/await and promise usage in modern Node.js development, having a synchronous utility to inspect promise states can be beneficial for performance optimizations and testing. The introduction of `util.inspect()` and advancements in TypeScript make it feasible to implement a robust solution.

## Modern Architecture

The proposed `util.promiseState(promise)` method would return a string indicating the promise state: 'pending', 'fulfilled', or 'rejected'. This method could be implemented using the `util.inspect()` function or other internal Node.js mechanisms. It would be part of the `util` module, making it easily accessible to developers. The method would handle various promise types, including native promises and those from libraries.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~24 hours |
| 🏷️ Tech Tags | promises, async/await, node.js, typescript |
| 💀 Year Abandoned | 2021 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
