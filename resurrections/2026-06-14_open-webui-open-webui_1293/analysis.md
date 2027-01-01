<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/open-webui/open-webui/issues/1293) on 2025-02-16.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: feat: better RAG

> Generalize the Documents tab to support multiple data sources, including folders, APIs, and databases.

**Why it will work now:** The ecosystem shift towards low-code and no-code tools, along with advancements in TypeScript and web development frameworks, makes this feature.

---

## Why It Died

The issue was likely abandoned due to its complexity and the need for significant development effort. The feature request involved generalizing the Documents tab to Data Sources, adding API connectors, and database connectors, which required substantial resources and planning. The team may have prioritized other tasks with more immediate impact or feasibility.

## Why 2026 Changes Everything

With advancements in TypeScript and modern web development frameworks, building and integrating API connectors and database connectors has become more manageable. The rise of low-code and no-code tools has also demonstrated the feasibility of such integrations. Additionally, the growing adoption of WebUI and Open-WebUI may have increased the demand for this feature, making it more viable.

## Modern Architecture

The modern design for this feature would involve creating a modular and extensible architecture for Data Sources. This could include a base class or interface for Data Sources, with concrete implementations for different types of sources (e.g., Document, Folder, API connector, database connector). The API connectors could utilize existing libraries like Axios or the Fetch API, while database connectors could leverage TypeORM or similar libraries. A plugin-based architecture could also be explored to facilitate easy addition of new Data Sources.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | open-webui, webui, typescript, api-connectors, database-connectors |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
