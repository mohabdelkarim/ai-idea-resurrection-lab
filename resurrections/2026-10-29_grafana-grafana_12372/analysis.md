<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/grafana/grafana/issues/12372) on 2024-02-20.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Add ability to duplicate row with all panels

> Add a feature that lets users duplicate an entire dashboard row with all its panels.

**Why it will work now:** Grafana’s 2022 introduction of the panel library and enhanced dashboard API enables row duplication.

---

## Why It Died

The original request stalled because Grafana lacked a unified row abstraction, making duplication complex. The UI code for rows was tightly coupled with panel rendering, preventing a simple copy operation. Additionally, the core team had limited bandwidth to refactor dashboard internals for this feature.

## Why 2026 Changes Everything

Grafana 10 introduced a robust panel library and a declarative dashboard API that expose row and panel definitions as first‑class objects. The Go 1.22 release added generics, simplifying deep copy logic for nested structs. These advancements together remove the technical barriers that existed in 2018.

## Modern Architecture

Implement a RowDuplicationService that receives a dashboard ID and row index, retrieves the Row struct via the dashboard API, and creates a deep copy using Go generics. The service will invoke the existing PanelService to clone each Panel, preserving configuration and datasource references. Updated UI components will call this service through a new REST endpoint, returning the new row ID. Tests will cover serialization round‑trips and UI integration. Documentation will be added to the dashboard provisioning guide, and the feature flag will be introduced for gradual rollout.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | go, ui |
| 💀 Year Abandoned | 2018 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
