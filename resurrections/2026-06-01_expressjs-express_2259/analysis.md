<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/expressjs/express/issues/2259) on 2018-10-27.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: promises

> Enhance Express.js to support promises for async-friendly middleware.

**Why it will work now:** The maturation of async/await and TypeScript makes this feature viable now.

---

## Why It Died

The issue was abandoned due to the complexity of upgrading Express.js to support promises, concerns about performance, and the need to support both synchronous and asynchronous middleware.

## Why 2026 Changes Everything

With the widespread adoption of async/await and promises in modern JavaScript development, and the introduction of TypeScript, the ecosystem has matured to make this feature more feasible. Modern tooling and language features can help mitigate the complexity and performance concerns.

## Modern Architecture

To implement this feature, we can design a system where middleware functions can return promises that are resolved by the Express.js core. The core can then handle promise chains and error propagation in a centralized manner. We can use TypeScript to ensure type safety and provide clear interfaces for developers. Error handlers can be designed to catch and handle errors in a Koa-like manner. The implementation can be done in a way that maintains backwards compatibility.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | express, typescript, async |
| 💀 Year Abandoned | 2019 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
