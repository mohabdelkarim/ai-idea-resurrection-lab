# feat: Allow reranker to be accessed via API instead of local model

**Repository:** [open-webui/open-webui](https://github.com/open-webui/open-webui)
**Issue:** [open-webui/open-webui#8478](https://github.com/open-webui/open-webui/issues/8478)
**Reactions:** 30 👍
**Created:** 2025-01-11T08:19:20Z
**Last Activity:** 2025-05-10T15:34:34Z
**Labels:** enhancement, good first issue, help wanted

---

## Original Description

**Is your feature request related to a problem? Please describe.**

Currently, the reranker model used in RAG can only be run locally after being pulled. However, there are now many MaaS providers offering rerankers. I would like to use reranker models via API within open-webui, which would make the server much lighter.

**Describe the solution you'd like**

Although the OpenAI API does not have a reranker API, there is a widely used API pattern for rerankers in MaaS, such as `/v1/rerank`, used by projects like siliconflow, xinference, and api-for-open-llm.

Like this:
```
curl --request POST \
  --url https://api.siliconflow.cn/v1/rerank \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '{
  "model": "BAAI/bge-reranker-v2-m3",
  "query": "Apple",
  "documents": [
    "apple",
    "banana",
    "fruit",
    "vegetable"
  ],
  "top_n": 4,
  "return_documents": false,
  "max_chunks_per_doc": 1024,
  "overlap_tokens": 80
}'
```

Thanks

---

*Resurrected by Resurrection Bot 🧬*
