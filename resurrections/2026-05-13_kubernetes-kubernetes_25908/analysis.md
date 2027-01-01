<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/kubernetes/kubernetes/issues/25908) on 2021-02-07.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Better support for sidecar containers in batch jobs

> Enhance Kubernetes Job API to better support sidecar containers in batch jobs.

**Why it will work now:** A clear solution now exists with matured Kubernetes APIs and tooling.

---

## Why It Died

The issue died due to lack of immediate priority and clear solutions. The existing workarounds required modifying the sidecar container to detect the main container's termination, which wasn't ideal. The problem seemed niche, and no straightforward solution was proposed.

## Why 2026 Changes Everything

With the advancements in Kubernetes' Job API, especially with the introduction of `Job` and `Pod` lifecycle hooks, and better support for graceful termination, a more elegant solution can be implemented. Tools like `kubectl` and APIs for managing Jobs have matured, making it feasible to address this issue.

## Modern Architecture

The modern design could involve introducing a new field in the Job API that specifies the main container(s) whose completion should trigger the termination of the Job, regardless of other containers' statuses. This could utilize existing patterns like `container probes` and `Pod lifecycle hooks`. Classes/APIs such as `Batch`, `Job`, and `Pod` controllers would need to be updated to handle this logic. The solution might also involve enhancing `kubectl` to provide easier management of such Jobs.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | kubernetes, job-api, batch, sidecar-containers |
| 💀 Year Abandoned | 2016 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
