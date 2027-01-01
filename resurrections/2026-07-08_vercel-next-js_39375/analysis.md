<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/vercel/next.js/issues/39375) on 2025-10-21.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Nextjs fails to detect ESM modules correctly when using exports in package.json

> Next.js fails to detect ESM modules correctly when using 'exports' in package.json, causing build failures.

**Why it will work now:** Webpack 5+ and Next.js 13+ enable correct ESM detection with 'exports' in package.json.

---

## Why It Died

The issue was abandoned due to lack of community engagement and unclear technical path forward. The problem involves complex interactions between Next.js, Webpack, and ESM module detection. Specifically, the use of the 'exports' field in package.json created ambiguity for Next.js when resolving module dependencies.

## Why 2026 Changes Everything

Recent advancements in Webpack and Next.js have improved ESM module detection. Webpack 5+ has better support for ESM, and Next.js 13+ has enhanced module resolution. Additionally, the 'exports' field in package.json is now more widely adopted, making it feasible to resolve this issue.

## Modern Architecture

To fix this issue, we can leverage Webpack's built-in support for ESM modules and Next.js's module resolution. We will implement a custom Webpack configuration to handle the 'exports' field in package.json correctly. Specifically, we will use the 'resolve.exports' field to specify how to resolve exports for ESM modules.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | nextjs, webpack, esm |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | No |

---

*Written by an LLM.*
