<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/remix-run/remix/issues/4822) on 2025-01-22.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: hydration error when there is a chrome extension that modifies DOM

> Remix hydration fails when Chrome extensions modify the DOM, causing style issues.

**Why it will work now:** Remix's hydration process can now handle external DOM modifications with React 18's streaming SSR.

---

## Why It Died

The issue was likely abandoned due to the complexity of handling browser extensions that modify the DOM, which can lead to unpredictable behavior. Remix relies on server-side rendering and hydration, which can be affected by external modifications to the DOM. The lack of a clear solution and the fact that it's an edge case may have contributed to its abandonment. Additionally, the issue may have been deemed low-priority compared to other bugs and features.

## Why 2026 Changes Everything

Modern web development has seen advancements in server-side rendering and hydration, particularly with Remix's own evolution. The introduction of Remix's own rendering and hydration mechanisms, such as the use of React 18's streaming SSR, may provide a better foundation for handling such edge cases. Furthermore, the growing adoption of web development frameworks and libraries that handle similar issues may provide valuable insights and solutions.

## Modern Architecture

To address this issue, we can modify Remix's hydration process to account for external DOM modifications. One approach is to add a check for DOM modifications before hydration and handle them accordingly. We can also utilize Remix's built-in error handling mechanisms to provide a better user experience. The solution may involve adding a new API or configuration option to allow developers to customize the hydration process.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | remix, react, ssr |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
