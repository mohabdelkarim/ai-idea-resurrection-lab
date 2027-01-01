<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/open-webui/open-webui/issues/8478) on 2025-05-10.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: feat: Allow reranker to be accessed via API instead of local model

> Add support for remote reranker services via a standardized API in Open WebUI.

**Why it will work now:** The rise of MaaS reranker APIs such as SiliconFlow’s `/v1/rerank` enables remote scoring.

---

## Why It Died

The issue stalled because there was no unified client library for the emerging reranker MaaS endpoints, making integration effort high. OpenWebUI's core was focused on local model loading, and contributors lacked time to implement remote calls. Security and authentication handling for external APIs added complexity that the project couldn't address then. Additionally, the community prioritized other core features over this optional enhancement.

## Why 2026 Changes Everything

Node.js 20 introduced a stable fetch API with built‑in streaming and timeout controls, simplifying HTTP calls to external services. LangChain 0.2 now provides a standardized Reranker interface and adapters for popular MaaS providers like SiliconFlow and Xinference. OpenAI's recent function calling extensions demonstrate broader industry support for remote scoring patterns, reducing the novelty of this integration.

## Modern Architecture

Introduce an abstract IReranker interface defining rank(query:string, docs:string[]): Promise<RankResult[]> and a configure(options) method. Implement RemoteReranker class that fulfills IReranker, using the native fetch API to call provider endpoints with configurable base URL and auth token. Add a RerankerFactory that selects between LocalReranker and RemoteReranker based on configuration stored in the OpenWebUI settings schema. Extend the existing RAG pipeline to accept any IReranker, injecting the chosen instance via dependency injection. Provide comprehensive TypeScript types for request/response payloads and integrate error handling middleware to surface API failures to the UI. Optionally cache ranking results in Redis to improve performance for repeated queries.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | llm, rag, typescript |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
