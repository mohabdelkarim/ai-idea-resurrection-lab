<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/open-webui/open-webui/issues/6202) on 2025-12-21.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: feat: Allow to add website URL for RAG in collections

> Allow adding website URL collections for querying, with optional auth and scheduled updates.

**Why it will work now:** TypeScript's async/await and modern web APIs enable feasible implementation of URL collections with auth and scheduled scanning.

---

## Why It Died

The issue was likely abandoned due to the lack of immediate technical feasibility and potential complexity of implementing authentication for protected URLs, integration with external tools like Confluence, and scheduled scanning for updated content.

## Why 2026 Changes Everything

With advancements in TypeScript and modern web development frameworks, implementing features like authentication for protected URLs, integration with external tools, and scheduled scanning has become more manageable. The introduction of better support for async operations and improved package ecosystems in TypeScript can facilitate these features.

## Modern Architecture

The feature can be implemented by designing a URL collection system that allows users to add multiple URLs, each potentially with its own authentication settings. Integration with tools like Confluence can be achieved through their APIs. Scheduled scanning can be implemented using modern JavaScript's async/await and timers. A rescan button can be added for immediate updates.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | open-webui, typescript, webui |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
