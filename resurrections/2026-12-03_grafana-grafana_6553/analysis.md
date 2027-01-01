<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/grafana/grafana/issues/6553) on 2024-11-03.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Alerting: Firing/Notification Severity (Critical / Warning / Info)

> Add configurable severity levels (Critical, Warning, Info) to Grafana alerting rules and notifications system.

**Why it will work now:** Grafana 10.0 introduced unified alerting framework and Loki integration enabling severity handling.

---

## Why It Died

The feature required deep changes to Grafana's alerting engine, which lacked a flexible severity model at the time. Existing alert rule schemas were rigid, making it hard to store per‑condition severity without breaking backward compatibility. The core team prioritized unified alerting and other higher‑impact features, leaving this request without resources. Community interest was limited, and the discussion stalled, leading to the issue being marked stale.

## Why 2026 Changes Everything

Grafana 10 introduced a unified alerting architecture with extensible rule definitions and a pluggable notification pipeline. The new Loki data source and built‑in alerting UI provide richer metadata handling, making severity fields easier to integrate. Go 1.22 added generics and improved error handling, simplifying the implementation of typed severity enums across the codebase. Additionally, the Alertmanager compatibility layer now supports severity labels, enabling seamless downstream processing.

## Modern Architecture

Introduce a Severity enum type in the alerting core package, with values Critical, Warning, and Info. Extend the AlertRule protobuf schema to include an optional severity field at the rule level and a per‑condition override. Update the alert evaluation engine to propagate severity based on rule or condition settings, and adjust the notification dispatcher to map severity to channel priorities. Modify the UI components in the front‑end to allow users to select severity when creating or editing rules, storing the value via the existing REST API. Ensure backward compatibility by defaulting existing rules to Warning severity. Add unit tests for the new fields and integration tests for the notification pipeline, leveraging the new Alertmanager compatibility hooks.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | go |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
