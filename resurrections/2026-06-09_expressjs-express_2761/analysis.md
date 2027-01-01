<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/expressjs/express/issues/2761) on 2025-03-28.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Support for module http2?

> Express.js will add native support for http2 protocol.

**Why it will work now:** Node.js now has stable http2 support and TypeScript facilitates better compatibility.

---

## Why It Died

The issue was abandoned due to the experimental nature of the http2 module at the time and compatibility issues. The node-http2 module had limitations and was not fully aligned with the Express framework. The problem seemed to be more related to the underlying http2 implementation rather than Express itself.

## Why 2026 Changes Everything

With the maturation of the http2 module and its incorporation into Node.js core (since Node.js 8.4.0), along with improvements in TypeScript support for modern Node.js features, this integration has become more feasible. The evolution of the Node.js ecosystem and better support for http2 in modern frameworks make this a viable feature.

## Modern Architecture

To implement http2 support in Express, we can leverage the built-in http2 module in Node.js. The design would involve creating an http2 adapter for Express, ensuring compatibility with existing middleware and routes. This would require updating the Express core to handle http2 streams and possibly introducing new APIs for handling http2-specific features like server push. Utilizing TypeScript would help in maintaining type safety and compatibility across different Node.js versions.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | express, http2, typescript |
| 💀 Year Abandoned | 2015 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
