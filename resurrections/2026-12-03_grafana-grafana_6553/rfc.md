# RFC: Alerting: Firing/Notification Severity (Critical / Warning / Info)

Summary
-------
Add a first‑class severity model to Grafana's alerting system.  A new `Severity` enum (Critical, Warning, Info) will be introduced in the core alerting package, persisted in the AlertRule protobuf, and exposed in the UI.  The change is fully backward compatible – existing rules default to `Warning`.  The severity value will be propagated through the evaluation engine and used by the notification dispatcher to set channel priorities and Alertmanager labels.

Motivation
----------
Operators increasingly need to differentiate alerts by business impact.  Critical alerts often trigger paging, Warning alerts generate on‑call emails, and Info alerts are logged for observability only.  Grafana currently treats all alerts equally, forcing users to implement ad‑hoc routing logic in downstream Alertmanager configurations.  With Grafana 10’s unified alerting architecture, extensible rule definitions, and native Alertmanager compatibility, the platform is now technically ready to store and act on severity metadata without breaking existing deployments.  Providing a built‑in severity field reduces configuration drift, improves incident response, and aligns Grafana with industry‑standard alerting practices (e.g., Prometheus Alertmanager severity label).

Detailed Design
---------------
1. **Core Enum**: Add `type Severity int32` in `pkg/services/alerting/models/severity.go` with constants `SeverityCritical = 0`, `SeverityWarning = 1`, `SeverityInfo = 2`. Implement `String()`, JSON marshaling, and protobuf enum mapping.
2. **Protobuf Extension**: Extend `alert.proto`:
   ```proto
   enum Severity {
     CRITICAL = 0;
     WARNING = 1;
     INFO = 2;
   }
   message AlertRule {
     // existing fields …
     optional Severity severity = 20 [default = WARNING];
     repeated Condition conditions = 30;
   }
   message Condition {
     // existing fields …
     optional Severity severity = 40; // overrides rule severity
   }
   ```
3. **Database Migration**: Add a nullable `severity` column to `alert_rule` table, defaulting to `WARNING`.  Migrate existing rows accordingly.
4. **Evaluation Engine**: When evaluating a rule, compute the effective severity for each condition (`condition.severity` if set else `rule.severity`).  Propagate this value in the `EvalMatch` struct passed to the notification pipeline.
5. **Notification Dispatcher**: Extend `Notifier` interface to accept `severity`.  Map severity to:
   - `Critical` → high priority channel, add `severity="critical"` label.
   - `Warning` → normal priority, label `severity="warning"`.
   - `Info` → low priority, label `severity="info"`.
   Existing notifiers will ignore the extra field, preserving behavior.
6. **UI Changes**: Add a dropdown in the Alert Rule editor (both classic and unified UI) for severity selection.  The front‑end will send the value via the existing `/api/alert-rules` endpoint; the backend will store it using the protobuf field.
7. **Backward Compatibility**: Default severity to `Warning` for any rule lacking the field.  The UI will display the current value, falling back to `Warning` for legacy rules.
8. **Testing**: Add unit tests for enum serialization, protobuf compatibility, and evaluation logic.  Integration tests will verify that a rule with `Critical` severity results in a notification containing the correct label and priority.

Drawbacks
--------
* **Increased Complexity**: Introducing per‑condition severity adds another dimension to rule evaluation, potentially confusing users if not documented well.
* **Database Migration Risk**: Adding a new column requires a careful migration on large installations; downtime must be minimized.
* **Notifier Overhead**: Some third‑party notifiers may need updates to respect the new priority mapping, though they will continue to function with default behavior.

Alternatives
------------
1. **Label‑Only Approach**: Store severity as a free‑form label in the rule’s metadata instead of a typed enum.  This would avoid schema changes but would lack compile‑time safety and UI validation.
2. **External Alertmanager Routing**: Keep Grafana agnostic of severity and rely entirely on downstream Alertmanager routing rules.  This places the burden on users and duplicates functionality already needed in Grafana.
3. **Single Global Severity**: Apply severity only at the rule level, not per condition.  Simpler but less expressive for complex rules with mixed impact.

Unresolved Questions
--------------------
* How should severity interact with existing `state` values (e.g., `alerting`, `no_data`)?  Should a `Critical` rule in `no_data` be treated differently?
* Will any existing alerting plugins need explicit version bumps to handle the new enum, and how should we communicate required updates?
* What is the best default priority mapping for third‑party notifiers that do not expose a priority concept?
* Should we expose severity in the Grafana Alerting API v2 for external automation tools, and if so, what versioning strategy should we adopt?

---

*RFC generated by Resurrection Bot 🧬*
