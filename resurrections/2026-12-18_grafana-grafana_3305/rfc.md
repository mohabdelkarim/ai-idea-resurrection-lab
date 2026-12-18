# RFC: Generic HTTP CSV / TSV datasource plugin

Summary
The proposal adds a first‑class Generic HTTP CSV/TSV datasource plugin to Grafana. The plugin will fetch a remote file over HTTP(S), parse it as CSV or TSV (configurable delimiter), map columns to time, value, and optional tags, and emit Grafana time‑series frames. It will be built with the modern Grafana Plugin SDK (v0.2) in Go for the backend and a React/TypeScript configuration UI using @grafana/ui components. The goal is to provide a low‑maintenance, community‑driven way to ingest arbitrary delimited time‑series data without writing custom code.

Motivation
Grafana users frequently receive telemetry in simple CSV/TSV files hosted on internal HTTP endpoints (e.g., IoT gateways, legacy monitoring systems, export jobs). Existing solutions require writing a custom backend datasource or converting data to InfluxDB/Prometheus, adding operational overhead. The original 2015 CSV plugin stalled due to lack of SDK support, fragile parsing, and poor CI. Since 2022 Grafana’s plugin ecosystem has matured: the SDK offers type‑safe DataSource interfaces, Go modules simplify dependency management, and the UI framework provides reusable form controls. Providing a generic CSV/TSV datasource now fills a real gap, lowers the barrier for quick data visualisation, and encourages contributions from the community.

Detailed Design
Backend (Go)
- Implement backend.DataSource interface with QueryData(ctx, req) ([]*backend.DataResponse, error).
- Configuration struct (CSVDataSourceSettings) includes: URL (string), HTTP method, headers map[string]string, delimiter (enum: comma, tab, custom), timeColumn (string), valueColumn (string), tagColumns ([]string), cacheTTL (duration), timeout (duration).
- Validation performed via plugin SDK validators; URL must be reachable, delimiter non‑empty.
- Data fetching uses net/http with context cancellation, optional basic auth, and optional TLS config.
- Parsing uses github.com/gocarina/gocsv (or encoding/csv for TSV) with a streaming approach: create a csv.Reader from resp.Body, set Comma rune, and iterate rows.
- Each row is converted to a data.Row, extracting timestamp (parsed with time.RFC3339 or custom layout), numeric value, and tags. Rows are appended to a data.Frame with fields: time (time.Time), value (float64), and tag fields (string).
- For large files, rows are streamed into a buffered channel; when the channel fills, the response is sent incrementally to Grafana using backend.StreamingResponse.
- Errors (malformed rows, missing columns) are collected and returned as partial data with an accompanying warning.
Frontend (React/TS)
- A configuration panel under Datasource Settings using @grafana/ui components: Input for URL, Select for HTTP method, SecretInput for auth token, MultiSelect for headers, RadioGroup for delimiter, TextInput for custom delimiter, and FieldSelect for column mapping (populated after a preview fetch).
- A “Preview” button triggers a lightweight fetch (limit 100 rows) via the plugin’s health check endpoint, returning column names for user mapping.
- The UI stores settings in the datasource JSON model; changes are persisted via the Grafana backend API.
Testing & CI
- Unit tests for parsing edge cases (quoted delimiters, missing fields, different timestamp formats).
- Integration tests using Grafana’s sandbox to spin up a mock HTTP server serving CSV/TSV payloads, verifying that panels display the expected time series.
- CI pipeline runs go test ./... and npm test for the UI, with linting via golangci-lint and eslint.
Documentation
- README with setup steps, example CSV files, and troubleshooting guide.
- Grafana docs page linking to the plugin marketplace entry.

Drawbacks
- Performance: Streaming large files over HTTP can be I/O bound; the plugin adds latency compared to native time‑series databases.
- Security: Allowing arbitrary URLs may expose Grafana to SSRF; mitigations include whitelist support and optional network policies.
- Feature scope: Advanced CSV features (multi‑line records, custom encodings) are not covered in the first release, potentially limiting some legacy datasets.

Alternatives
1. Use existing SimpleJSON datasource with a custom micro‑service that converts CSV to JSON – adds operational overhead and duplicate code.
2. Write a one‑off backend plugin per data source – reduces reuse and increases maintenance burden.
3. Export CSV to Prometheus via exporters – not feasible for ad‑hoc files and requires additional infrastructure.
The generic plugin consolidates these alternatives into a single, maintainable component.

Unresolved Questions
- Should the plugin support authentication schemes beyond Basic (e.g., OAuth2, API keys) in the first iteration?
- What is the best strategy for handling time zones and custom timestamp layouts – expose a format string UI or rely on auto‑detect?
- How aggressive should the caching layer be (ETag/If-Modified-Since) to balance freshness vs. load on the source server?
- Will we need a per‑datasource rate‑limit configuration to prevent abuse in multi‑tenant Grafana deployments?
- Should we provide a “transform script” hook (e.g., JavaScript) for complex column calculations, or keep the plugin minimal?
Addressing these questions will be part of the follow‑up design sprint before the first public beta.

---

*RFC generated by Resurrection Bot 🧬*
