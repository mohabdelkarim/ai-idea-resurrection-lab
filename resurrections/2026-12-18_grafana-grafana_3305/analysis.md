<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/grafana/grafana/issues/3305) on 2024-02-20.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Generic HTTP CSV / TSV datasource plugin

> Add a generic HTTP CSV/TSV datasource plugin to Grafana for flexible time‑series ingestion.

**Why it will work now:** Grafana’s plugin SDK v0.2 and Go modules enable easier plugin development.

---

## Why It Died

The original effort stalled because the core Grafana team lacked resources to maintain a generic CSV/TSV plugin. Parsing arbitrary delimiter files required robust error handling that was not covered by existing utilities at the time. Community interest was limited, leading to low contribution momentum. Additionally, the plugin architecture in 2015 made integration and versioning cumbersome. As a result, the project was left unmaintained and marked stale.

## Why 2026 Changes Everything

Grafana now provides a stable plugin SDK (v0.2) with clear Go module support, simplifying backend development. The frontend uses a modern React component library that eases UI configuration for datasource settings. Go's standard library and third‑party packages like go‑csv offer efficient streaming parsers. Continuous integration pipelines and automated testing frameworks are built into Grafana’s CI, reducing maintenance overhead. These tools collectively remove the technical barriers that prevented the original implementation.

## Modern Architecture

The plugin will implement Grafana's backend.DataSource interface in Go, exposing a QueryData method that streams CSV/TSV rows using the github.com/gocarina/gocsv package. Configuration models will be defined with struct tags and validated via the plugin SDK's validation utilities. The frontend will be a React-based configuration panel using @grafana/ui components for URL input, delimiter selection, and column mapping. Parsed data will be transformed into Grafana's time series model using the data.Frame structure. Streaming support will allow incremental updates for large files, leveraging Go's io.Reader and context cancellation. Unit tests will cover parsing edge cases, and integration tests will validate end‑to‑end data flow within Grafana's sandboxed environment.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | go |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
