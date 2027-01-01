<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/streamlit/streamlit/issues/439) on 2026-04-10 by [this change](https://github.com/streamlit/streamlit/pull/14553).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Support custom HTTP requests

> Streamlit should support custom HTTP requests for enhanced app functionality.

**Why it will work now:** Python's async HTTP libraries and modern web frameworks now enable efficient custom HTTP request handling.

---

## Why It Died

The issue was abandoned due to the complexity of implementing a custom HTTP request feature within Streamlit's existing 'run from the top' architecture. The maintainers likely faced challenges in balancing the feature's benefits with the potential refactoring required. Additionally, the discussion around API proposals and community voting suggests that the team may have been evaluating the feature's priority and implementation details. The lack of a clear path forward at the time led to the issue being set aside.

## Why 2026 Changes Everything

Recent advancements in Python's HTTP libraries, such as httpx and aiohttp, provide more efficient and flexible ways to handle HTTP requests. Streamlit's growing popularity and the increasing demand for custom HTTP requests in data applications make this feature more feasible. The introduction of new tools and libraries like Starlette and FastAPI for building async web applications could also simplify the implementation.

## Modern Architecture

To implement this feature, we could leverage Python's async capabilities and libraries like aiohttp or httpx to handle HTTP requests. A new module, e.g., `streamlit.server`, could be introduced to manage custom routes and requests. This module would integrate with Streamlit's existing app lifecycle, allowing developers to define custom routes and handlers using a simple API, such as `@st.server.route('/api/data')`. The implementation would need to consider backward compatibility and potential performance implications.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | streamlit, python, http |
| 💀 Year Abandoned | 2019 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
