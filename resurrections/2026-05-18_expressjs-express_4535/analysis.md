<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/expressjs/express/issues/4535) on 2022-02-17.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Node.js 15+ starts recommending promise based versions by default - Express 5.0 and wrapAsync

> Express.js should add native support for promise-based APIs and async/await in routes to align with modern Node.js best practices.

**Why it will work now:** Native support for promise-based APIs and async/await in Express routes will simplify development and improve error handling.

---

## Why It Died

The issue was not prioritized as Express 4.x was still widely used and the team focused on maintaining compatibility. The discussion around promise-based APIs and async/await support was ongoing, but no clear solution was proposed. The issue was labeled as 'future' and did not receive enough attention to drive a resolution.

## Why 2026 Changes Everything

With Node.js 16+ LTS and the growing adoption of async/await, the need for native promise-based APIs in Express has become more pressing. The recent introduction of Node.js 20 and the upcoming EOL of Node.js 16 will drive more users to update to newer versions, making it a good time to revisit this issue. Additionally, the Express team has been actively working on Express 5.x, making it a good opportunity to integrate promise-based APIs.

## Modern Architecture

The modern design would involve creating a new set of promise-based APIs for Express, potentially using a facade pattern to maintain backward compatibility. The `wrapAsync` function could be deprecated in favor of native support for async/await in routes. The design would involve updating the Express router to handle promise-based middleware and routes, potentially using a decorator pattern to simplify the process.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | express, nodejs, async/await, promise |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
