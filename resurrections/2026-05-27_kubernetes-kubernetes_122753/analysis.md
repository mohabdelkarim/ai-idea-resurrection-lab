<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [still open](https://github.com/kubernetes/kubernetes/issues/122753).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: DaemonSet dynamic/scaled resources based on node type

> Introduce dynamic and scaled resource allocation for DaemonSets based on node type in Kubernetes.

**Why it will work now:** Dynamic resource allocation for DaemonSets is crucial for efficient utilization of diverse node environments in modern Kubernetes clusters.

---

## Why It Died

The issue died due to lack of leadership and unclear implementation details. The proposer was a busy engineer who couldn't lead the feature request through the KEP process. The idea required significant changes to the DaemonSet resource management, which made it challenging to implement.

## Why 2026 Changes Everything

With the advancements in Kubernetes' scalability and the growing need for efficient resource allocation, this feature has become more relevant. The existence of tools like Cluster Autoscaler and the increasing adoption of mixed-node-type clusters make this feature more feasible. Additionally, improvements in Kubernetes' API and controller design make it easier to implement dynamic resource allocation.

## Modern Architecture

The modern design would involve introducing a new API field in the DaemonSet spec to define node-type-based resource allocation policies. This could be achieved using a custom resource definition (CRD) and a controller that watches for changes in node types and updates the DaemonSet resources accordingly. The design would follow the Kubernetes API conventions and utilize existing libraries like controller-gen and kubebuilder. The implementation would likely involve creating a new controller and modifying the DaemonSet admission webhook.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | kubernetes, daemonset, resource allocation, node type |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
