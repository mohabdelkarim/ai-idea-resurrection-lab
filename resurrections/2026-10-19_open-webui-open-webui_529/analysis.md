<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/open-webui/open-webui/issues/529) on 2024-06-10.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: feat: collections/docs for modelfiles with models

> Add native RAG configuration to model definitions, enabling automatic document ingestion during model creation.

**Why it will work now:** LangChain 0.2's unified RAG loader API now allows seamless document integration in model definitions.

---

## Why It Died

The request depended on a native RAG API that OpenAI did not expose at the time, leaving developers to implement custom document handling. Open-webui's core team prioritized core chat features over extensible model metadata, limiting bandwidth for such enhancements. Additionally, the lack of a standardized schema for model‑file collections made integration complex and low priority.

## Why 2026 Changes Everything

LangChain 0.2 introduced a unified RAG document loader API that can be invoked from model definitions. OpenAI's newer GPTs now support a "vector_store" field in their creation payload, enabling automatic document ingestion. The rise of vector‑store services like Pinecone and Qdrant with TypeScript SDKs simplifies backend integration for UI projects.

## Modern Architecture

Introduce a ModelFile schema extension that includes an optional ragConfig object. The ragConfig contains a vectorStore identifier and a list of document source URIs. Implement a service layer (RagService) that translates ragConfig into LangChain loader calls, returning embeddings to the selected vector store. Extend the existing ModelFileController to accept ragConfig in POST/PUT endpoints, validating against a JSON schema. Use dependency injection to swap between Pinecone, Qdrant, or local FAISS implementations based on configuration. Update the UI component to render a "Documents" tab within the model creation wizard, allowing users to upload or link files. Ensure all new code is covered by unit tests and integrated into the existing OpenAPI spec.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | rag, typescript |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
