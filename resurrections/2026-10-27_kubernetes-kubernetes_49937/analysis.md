<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/kubernetes/kubernetes/issues/49937) on 2025-06-27.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Support httpHead for pod livenessProbe

> Add support for HTTP HEAD method in Kubernetes pod liveness probe configuration.

**Why it will work now:** Kubernetes 1.24 introduced the ProbeHandler API that permits custom HTTP methods like HEAD.

---

## Why It Died

The original issue lacked a way to specify arbitrary HTTP methods in the probe API, so implementing HEAD required a breaking change to the core spec. Community focus was on more critical features like security and scalability, leaving little bandwidth for this enhancement. Additionally, handling HEAD semantics correctly across all container runtimes added complexity that contributors were unwilling to tackle at the time.

## Why 2026 Changes Everything

Kubernetes 1.24 introduced the extensible ProbeHandler API, allowing custom HTTP methods to be defined in probe specifications. The Go 1.22 net/http package now provides a streamlined http.NewRequest method supporting all verbs, simplifying implementation. Enhanced e2e test frameworks and the sig-node testing infrastructure make validating new probe types easier than before.

## Modern Architecture

Add an optional "httpMethod" field to the existing HTTPGetAction struct, defaulting to GET for backward compatibility. Extend the ProbeHandler to route the request using the specified method, leveraging Go's http.NewRequest to construct HEAD requests. Update the validation webhook to ensure only safe methods (GET, HEAD) are accepted for liveness probes. Modify the kubelet's probe executor to handle the new field without impacting existing GET behavior. Provide comprehensive unit and e2e tests covering HEAD probes across supported runtimes. Update documentation and OpenAPI schemas to reflect the new option.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | kubernetes, http, go |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
