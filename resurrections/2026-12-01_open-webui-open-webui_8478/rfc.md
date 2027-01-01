# RFC: feat: Allow reranker to be accessed via API instead of local model

1. Summary
Add a pluggable reranker abstraction to Open WebUI that can operate either on a local model or via a remote service exposed through a standardized HTTP API. The change introduces an IReranker TypeScript interface, a RemoteReranker implementation that uses the native fetch API, a factory to select the appropriate backend based on configuration, and integration points in the existing RAG pipeline. Optional Redis caching and robust error handling are included.

2. Motivation
Open WebUI currently only supports local reranker models, which limits deployment flexibility and forces users to allocate GPU resources for a task that can often be off‑loaded to inexpensive SaaS endpoints. Since 2024 several providers (SiliconFlow, Xinference, Cohere) have released Reranker‑as‑a‑Service APIs with stable contracts. Node.js 20 now ships a built‑in fetch implementation with streaming, timeout, and abort support, removing the need for third‑party HTTP libraries. LangChain 0.2 also defines a common Reranker interface, making it straightforward to align Open WebUI’s abstraction. Enabling remote rerankers will lower the barrier for small teams, improve scalability, and future‑proof the product against evolving model ecosystems.

3. Detailed Design
- **IReranker Interface**: Define in `src/reranker/types.ts`
  ```ts
  export interface RankResult { docId: string; score: number; }
  export interface IReranker {
    configure(opts: RerankerOptions): void;
    rank(query: string, docs: string[]): Promise<RankResult[]>;
  }
  export type RerankerOptions = {
    baseUrl?: string; // for remote
    apiKey?: string;
    modelId?: string; // optional provider model identifier
    timeoutMs?: number;
    cacheTtlSec?: number;
  };
  ```
- **LocalReranker**: Wrapper around existing HuggingFace/transformers reranker, implements IReranker unchanged.
- **RemoteReranker**: New class in `src/reranker/remote.ts`
  * Uses `globalThis.fetch` with AbortController for timeout.
  * Sends JSON payload `{ query, documents }` to `${baseUrl}/rank`.
  * Includes `Authorization: Bearer <apiKey>` header if provided.
  * Parses response `{ results: [{ doc_id, score }] }` into `RankResult[]`.
  * Handles HTTP errors, network failures, and malformed payloads, throwing a `RerankerError` that bubbles to UI.
- **RerankerFactory**: Reads `settings.reranker.type` (`"local" | "remote"`) from Open WebUI config schema and returns an instantiated IReranker.
- **Dependency Injection**: Modify `src/pipeline/rag.ts` to accept an `IReranker` argument; the server bootstrap will call `RerankerFactory.create()` and pass the instance.
- **Configuration UI**: Extend Settings page with a toggle for Remote Reranker, fields for Base URL, API Key, Model ID, Timeout, and Cache TTL.
- **Caching Layer**: Optional Redis cache (enabled via `settings.reranker.cacheEnabled`). Cache key = `hash(query+docs)`, value = serialized `RankResult[]`. TTL respects `cacheTtlSec`.
- **Error Middleware**: Add `src/middleware/rerankerError.ts` to translate `RerankerError` into HTTP 502 responses with a user‑friendly message displayed in the UI.
- **Testing**: Unit tests for RemoteReranker using `msw` mock server, integration tests for factory selection, and end‑to‑end tests covering UI configuration.

4. Drawbacks
- Introduces a network dependency; outages or latency of external services can degrade user experience.
- Requires secure handling of API keys; misconfiguration could expose credentials.
- Adds complexity to the codebase (factory, DI, caching) which may increase maintenance burden.
- Remote providers may have rate limits; without proper back‑off logic the UI could become unresponsive under heavy load.

5. Alternatives
- **Stay Local Only**: Continue to rely solely on on‑device rerankers, avoiding external calls but limiting scalability.
- **CLI Wrapper**: Ship a separate CLI tool that proxies reranking to remote services; this keeps core UI unchanged but adds operational overhead for users.
- **Third‑Party SDK**: Use provider‑specific SDKs instead of a generic fetch layer; however this would lock the code to particular vendors and increase bundle size.

6. Unresolved Questions
- Which providers should be listed as “recommended” in the UI, and how will we keep their endpoint specifications up to date?
- Should we support batch ranking (multiple queries in one request) to improve throughput for high‑traffic deployments?
- What is the best strategy for rotating or revoking API keys when a user updates credentials?
- How will we monitor and alert on remote reranker latency or failure rates in production?
- Is there a need for a fallback mechanism (e.g., automatically switch to local reranker on remote failure) to improve resilience?

---

*Drafted by an LLM.*
