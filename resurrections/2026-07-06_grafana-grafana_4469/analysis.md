<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/grafana/grafana/issues/4469) on 2024-12-12.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: [Feature Request] Option to align/match Y-axis width 

> Add an option to align Y-axis widths across multiple graph panels.

**Why it will work now:** Grafana's new visualization libraries and plugin architecture enable customizable axis rendering.

---

## Why It Died

The issue was likely abandoned due to the complexity of implementing a feature that requires changes to the rendering engine of Grafana's graph panels. At the time, Grafana's architecture may not have allowed for easy implementation of this feature. Additionally, the issue did not receive enough attention and traction from the community or the development team. The feature request was also not prioritized among other tasks.

## Why 2026 Changes Everything

With the advancements in Grafana's plugin architecture and the introduction of new visualization libraries, it is now possible to revisit this feature request. The new libraries provide more flexibility and customization options, making it feasible to implement a solution. Additionally, the growing demand for better data visualization and comparison tools in Grafana's user community makes this feature more relevant.

## Modern Architecture

To implement this feature, we can leverage Grafana's existing plugin architecture and utilize React and Redux to manage state changes. We can introduce a new configuration option for graph panels that allows users to enable axis width alignment. This would involve updating the graph panel's rendering logic to take into account the maximum axis width across all panels in a row. We can use Grafana's existing theme and styling system to ensure a consistent look and feel.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | grafana, graph panel, visualization |
| 💀 Year Abandoned | 2016 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
