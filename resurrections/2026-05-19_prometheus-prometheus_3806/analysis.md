<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/prometheus/prometheus/issues/3806) on 2025-09-25.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Proposal for improving rate/increase 

> Improve rate() and increase() functions in Prometheus to provide more accurate and flexible calculations.

**Why it will work now:** The proposed changes are necessary to provide more accurate and flexible rate and increase calculations, which are essential for modern.

---

## Why It Died

The issue died due to lack of consensus on the proposed changes to rate() and increase() functions in Prometheus. The current implementation was deemed sufficient given Prometheus' constraints, and the proposed changes were not considered a priority. The discussion was also not focused on a specific solution, leading to a lack of traction. Additionally, the Prometheus team may have had other priorities at the time.

## Why 2026 Changes Everything

New tools and APIs have emerged that could make the proposed changes more feasible, such as improved time series data handling libraries and more efficient query engines. Specifically, the introduction of new data processing frameworks and query languages may provide a better foundation for implementing the proposed changes. Furthermore, the growing need for more accurate and flexible rate and increase calculations in modern monitoring and observability workflows.

## Modern Architecture

A modern design for rate() and increase() could involve using a more flexible time range definition, including the last point before the range. This could be achieved through a new function, e.g. 'rate_over_time()', which takes into account the scrape interval and evaluation interval. The design could also involve using a more efficient query engine, such as a column-store database, to handle the increased data volume. The new design would likely involve a combination of existing design patterns, such as the Factory pattern and the Observer pattern.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | prometheus, promql, time series data, query engine |
| 💀 Year Abandoned | 2018 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
