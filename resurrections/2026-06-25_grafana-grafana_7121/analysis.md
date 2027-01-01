<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/grafana/grafana/issues/7121) on 2024-05-27.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: [Feature request] Email templating in Alert engine

> Email templating engine for Grafana's alerting feature to enable customizable email alerts.

**Why it will work now:** The Go templating library advancements enable a robust email templating engine for Grafana's alerting feature.

---

## Why It Died

The issue was abandoned likely due to the complexity of implementing a templating engine for email alerts, which required significant development effort and coordination with the Grafana team. At the time, the team may have prioritized other features and bug fixes. Additionally, the lack of clear requirements and the need for a robust templating engine may have contributed to its abandonment.

## Why 2026 Changes Everything

With the advancements in Go templating libraries, such as Go templates and text/template, it has become more feasible to implement a robust and customizable email templating engine. The Grafana team's growth and the increasing demand for customizable alerts have made it a more pressing feature to implement. Furthermore, the introduction of new features in Grafana, such as data source plugins and improved alerting capabilities, have laid the groundwork for a templating engine.

## Modern Architecture

The modern design for email templating in Grafana's alert engine could involve using Go templates to render email templates. The engine could utilize a template registry to store and manage templates, and a data model to provide context for templating. The implementation could also involve integrating with existing Grafana features, such as data source plugins and alerting capabilities, to provide a seamless user experience. The templating engine could support various data types, including metrics, dashboard variables, and alert metadata.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | grafana, go, templating, alerting, notifications |
| 💀 Year Abandoned | 2017 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
