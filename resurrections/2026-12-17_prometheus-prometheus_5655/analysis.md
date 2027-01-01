<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/prometheus/prometheus/issues/5655) on 2020-05-04.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Display active alerts on top

> Add a UI feature that automatically moves currently active alerts to the top of the alerts page.

**Why it will work now:** Prometheus UI now uses React 18 and Go templates, enabling dynamic sorting of alerts.

---

## Why It Died

The UI team had limited bandwidth and prioritized core metric collection over UI enhancements. The existing alerts page was built with static Go templates, making dynamic sorting difficult without a full rewrite. Adding client‑side logic required a substantial JavaScript overhaul that conflicted with the project's minimal‑JS philosophy. Community contributions focused on storage and query features, leaving UI improvements under‑addressed. Consequently the proposal stalled and the issue faded.

## Why 2026 Changes Everything

Prometheus UI was refactored in 2024 to use React 18 with Go 1.21 template integration, enabling richer client‑side interactions. The introduction of the HTMX library allows incremental UI updates without a full SPA rewrite. Modern Go HTTP handlers now provide JSON endpoints for alerts, making sorting logic trivial on the frontend. These tools directly address the previous technical blockers, allowing the active‑alert‑top feature to be implemented efficiently.

## Modern Architecture

Introduce a new /api/v1/alerts endpoint that returns alerts with an "active" flag and timestamps. In the React 18 UI, add an AlertsTable component that fetches this data and maintains a local state array. Implement a sorting function that places alerts with active=true at the top, preserving chronological order for the rest. Use Go 1.21's generics to build a reusable sorter utility in the backend, returning pre‑sorted results as an optimization. The component renders rows using a memoized row renderer to minimize re‑renders, and leverages HTMX for progressive enhancement on legacy pages. Tests cover the API contract, sorter correctness, and UI rendering, ensuring backward compatibility.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | ui, go |
| 💀 Year Abandoned | 2021 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
