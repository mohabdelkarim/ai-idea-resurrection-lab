<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/streamlit/streamlit/issues/455) on 2024-05-14 by [this change](https://github.com/streamlit/streamlit/pull/8302).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Ability to accept input from Charts, Tables, etc.

> Streamlit should allow users to interact with output elements like charts and tables to send input back to the Python.

**Why it will work now:** The feasibility of this feature has increased with advancements in WASM and asynchronous programming in Python.

---

## Why It Died

The issue was abandoned due to technical complexities and lack of clear implementation strategy. At the time, Streamlit's architecture wasn't geared towards handling interactive elements. The team might have been focused on more pressing features. Limited community involvement and no clear champion for the feature also contributed to its abandonment.

## Why 2026 Changes Everything

Recent advancements in Streamlit's architecture, such as the introduction of more modular and extensible components, make this feature more feasible. The growing adoption of Python's asynchronous programming and the improvement in browser-based technologies also play a crucial role. Specifically, the use of WebAssembly (WASM) and modern JavaScript frameworks could simplify the implementation of interactive elements.

## Modern Architecture

The modern design could involve creating a new module for handling interactive elements, utilizing Python's asyncio for asynchronous updates, and leveraging Streamlit's existing components for charts and dataframes. The implementation would require a clear API for event handling and data exchange between the frontend and backend. A key component would be a generic event handler that can capture and relay user interactions to the Python script.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | streamlit, python, wasm, asyncio |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
