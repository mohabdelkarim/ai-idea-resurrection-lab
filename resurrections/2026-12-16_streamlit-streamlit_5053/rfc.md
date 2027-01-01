# RFC: Defered data for download button

1. Summary
Add deferred data loading and streaming support to Streamlit's `st.download_button`. The component will accept either static data (bytes, str, pandas DataFrame, etc.) or a callable (sync or async) that produces bytes, a file‑like object, or an async generator yielding byte chunks. When the user clicks the button, Streamlit will invoke the callable in an asynchronous task, stream the resulting data back to the browser, and handle timeouts, errors, and type validation. Backward compatibility is preserved; existing usages continue to work unchanged.

2. Motivation
The original download button required the entire payload to be materialized in memory before the HTTP response was sent. This prevented use‑cases such as generating large CSVs on‑the‑fly, streaming video/audio, or serving data that is only known after a long computation. With Streamlit 1.30's experimental async callbacks and the new `st.experimental_file_manager` API, we now have a safe, non‑blocking way to produce and stream data. Providing this capability will:
- Reduce memory pressure for large files.
- Enable real‑time data generation (e.g., live logs, incremental reports).
- Align Streamlit with modern Python async patterns, improving developer ergonomics.
- Keep the UI unchanged, so existing dashboards need no migration.

3. Detailed Design
**API Changes**
```python
st.download_button(
    label: str,
    data: Union[bytes, str, pathlib.Path, pandas.DataFrame, Callable[[], Union[bytes, IO]], AsyncCallable[[], AsyncGenerator[bytes, None]]],
    file_name: str | None = None,
    mime: str | None = None,
    timeout: int = 30,
)
```
- If `data` is a callable, Streamlit registers it with the runtime's async task manager.
- For async callables returning an async generator, each yielded chunk is forwarded to the HTTP response via `st.experimental_file_manager.stream_response`.
- A new endpoint `/download/{session_id}/{component_id}` is added. On click, the frontend issues a GET request; the server starts the task, streams chunks, and closes the connection when the generator finishes.
- Errors are captured and sent back as a JSON error payload; the UI shows a toast.
- Timeouts abort the task and return a 504.

**Runtime Changes**
- Extend `streamlit.runtime.scriptrunner` with `AsyncTaskRunner` that uses `asyncio.create_task` and a bounded thread‑pool for sync callables.
- Integrate with `st.experimental_file_manager` which now exposes `stream_response(generator, mime, file_name)`.
- Add type‑checking in `download_button` to ensure the callable returns an acceptable type.

**Security & Thread Safety**
- All file I/O is performed through the experimental file manager, which sanitizes paths and enforces read‑only access.
- The async task runs in the same sandbox as other user code, preserving the existing security model.

4. Drawbacks
- Introduces additional complexity in the core runtime (async task scheduler, new endpoint).
- Async generators may hide bugs where the generator never terminates, leading to hung connections; we mitigate with a configurable timeout but developers must still be careful.
- Slight increase in latency for the first byte, as the task must be scheduled before streaming begins.
- The feature is experimental; older Python versions (<3.12) will not benefit from native async generators, limiting adoption.

5. Alternatives
- **Pre‑compute and cache**: Users could generate the file ahead of time and store it in a temporary location, then serve it statically. This avoids runtime changes but re‑introduces memory/disk overhead and defeats on‑demand generation.
- **Separate streaming API**: Create a new `st.stream_download` component distinct from `download_button`. This would keep the original button simple but would fragment the API surface and increase learning curve.
- **External service**: Offload large file generation to a microservice and provide a URL. While viable, it moves responsibility away from Streamlit and adds operational complexity.

6. Unresolved Questions
- What should be the default timeout? We propose 30 seconds, but different workloads may need longer.
- How will we expose progress feedback (e.g., a spinner) while the async task prepares data?
- Should we allow cancellation of an in‑progress download from the UI?
- How will this interact with Streamlit Cloud's resource limits (CPU, memory, execution time)?
- Need to define clear error codes for common failure modes (generation error, timeout, invalid return type).

---

*Drafted by an LLM.*
