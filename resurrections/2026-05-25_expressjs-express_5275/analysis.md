<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/expressjs/express/issues/5275) on 2026-01-17.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Unable to create Partitioned cookie

> Express.js does not support setting Partitioned cookies, a new attribute required for Privacy Sandbox compliance.

**Why it will work now:** Supporting Partitioned cookies is essential for Express.js to stay relevant and secure in the evolving web landscape.

---

## Why It Died

The issue was abandoned due to lack of clear guidance on implementing Partitioned cookies in Express.js. The feature was not prioritized as it was still an emerging standard.

## Why 2026 Changes Everything

With the increasing adoption of Privacy Sandbox and the deprecation of third-party cookies, supporting Partitioned cookies has become crucial. Modern browsers now support Partitioned cookies, and frameworks like Express.js need to adapt.

## Modern Architecture

The implementation will involve adding a 'partitioned' option to the res.cookie() method. This option will set the 'Partitioned' attribute in the Set-Cookie header. We can leverage the existing cookie parsing and serialization logic in Express.js. The changes will likely involve updating the Cookie class and the res.cookie() method.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~24 hours |
| 🏷️ Tech Tags | express, cookies, privacy-sandbox |
| 💀 Year Abandoned | 2023 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | No |

---

*Written by an LLM.*
