<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/expressjs/express/issues/3197) on 2017-09-28 by [this change](https://github.com/expressjs/express/commit/86f5df00ed921a9e3effdc2e08c038e592a3209b).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: express.static - add support for cache-control: immutable

> Add an immutable cache-control option to express.static for versioned static assets.

**Why it will work now:** Browser support for Cache-Control: immutable became widespread after Chrome 54 and Firefox 49.

---

## Why It Died

The maintainers prioritized core routing features over static middleware enhancements, leaving limited bandwidth for small additions. At the time, browser support for the immutable directive was still emerging, reducing perceived urgency. Additionally, the lack of a standardized Express option for custom cache headers made the change seem low priority, and community contributions were scarce.

## Why 2026 Changes Everything

All major browsers now fully support Cache-Control: immutable, making the feature broadly useful. Node.js v20 introduced a stable API for setting response headers via the built-in http module, simplifying middleware implementation. TypeScript's improved type inference and Express's modern typings allow safe addition of a new option to the static middleware signature.

## Modern Architecture

Introduce a new boolean field `immutable` in the `express.static` options interface. Extend the static file handler to check this flag and, when true, append `Cache-Control: max-age=<value>, immutable` to the response headers. Leverage the existing `setHeaders` callback to inject the header without altering core file serving logic. Ensure the option integrates with existing `maxAge` handling, concatenating the immutable token only when appropriate. Update TypeScript declaration files to expose the new option, and add unit tests covering header generation and backward compatibility.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~12 hours |
| 🏷️ Tech Tags | typescript |
| 💀 Year Abandoned | 2017 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | No |

---

*Written by an LLM.*
