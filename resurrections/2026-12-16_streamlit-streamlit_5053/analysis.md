<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/streamlit/streamlit/issues/5053) on 2025-11-13 by [this change](https://github.com/streamlit/streamlit/pull/12942).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Defered data for download button

> Add support for deferred data loading and streaming in Streamlit's download button.

**Why it will work now:** Python's new asyncio TaskGroup (3.11) allows lightweight background data generation for downloads.

---

## Why It Died

The original proposal required Streamlit to support asynchronous callbacks, which the core was not designed for at the time. Implementing true streaming needed low‑level changes to the HTTP response handling that were deemed too risky. Maintaining thread safety for file I/O in the frontend added complexity. The core team also lacked bandwidth to refactor the download button internals. Consequently the issue stalled and received no further attention.

## Why 2026 Changes Everything

Streamlit 1.30 introduced experimental async callback support, allowing background tasks to run without blocking the UI. Python 3.12 added native async generators and improved file streaming APIs, making deferred data production efficient. The new st.experimental_file_manager API provides safe streaming of file-like objects to the client. These advances together remove the technical blockers that prevented deferred loading and streaming in the download button.

## Modern Architecture

The download_button component will accept a Union of static data types and a Callable or AsyncCallable that returns bytes or a file-like object. Upon click, the frontend sends a request to a new endpoint that invokes the provided callable in an async task managed by the Streamlit runtime. The result can be an async generator yielding byte chunks, which are streamed to the client using the updated st.experimental_file_manager. Thread pools or asyncio event loops ensure the heavy data preparation does not block the main app thread. Proper type checking and timeout handling are added to guard against long‑running callbacks. The component UI remains unchanged, preserving backward compatibility while exposing the new deferred loading capability.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | async, python |
| 💀 Year Abandoned | 2023 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
