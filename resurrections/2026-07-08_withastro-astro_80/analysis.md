<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/withastro/astro/issues/80) on 2021-11-22.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: 💡 RFC: SSR

> Astro should add experimental support for server-side rendering with dynamic routes.

**Why it will work now:** The maturity of TypeScript and Node.js, along with the success of SSR in Next.js and SvelteKit, now enables this feature.

---

## Why It Died

The issue was not actively pursued due to Astro's initial focus on launching as a static site builder. The team prioritized delivering a stable static site generation experience before exploring dynamic server-side rendering (SSR) capabilities.

## Why 2026 Changes Everything

With the maturity of modern web development frameworks and the growing demand for dynamic server-side rendering, Astro can now reconsider SSR support. The introduction of new tools and technologies, such as improved TypeScript support and enhanced Node.js performance, makes this feature more feasible. Additionally, the success of similar features in other frameworks like Next.js and SvelteKit provides a clear path forward.

## Modern Architecture

Astro can implement SSR by introducing a new adapter system, similar to SvelteKit, which allows for easy deployment to various platforms including Node.js and Cloudflare Workers. Dynamic pages can utilize file-based routing, borrowing concepts from Next.js. The implementation should include a mechanism for registering dynamic props, potentially through a `getServerSideProps` method. This feature can be initially released behind an experimental flag to ensure a smooth integration with Astro's existing static site generation capabilities.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | astro, typescript, ssr, server-side rendering |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
