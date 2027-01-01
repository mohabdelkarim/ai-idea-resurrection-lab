<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/kubernetes/kubernetes/issues/78761) on 2022-10-16.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: HPA doesn't scale down to minReplicas even though metric is under target

> HPA fails to scale down to minReplicas when metric is under target, causing inefficient resource usage.

**Why it will work now:** The problem persists due to outdated scaling logic in HPA, but recent advancements in Kubernetes metrics and scaling algorithms now.

---

## Why It Died

The issue was likely abandoned due to the complexity of the HPA scaling logic and the lack of clear reproducer or debuggable state. Specifically, the problem seemed to stem from the HPA's inability to scale down to minReplicas even when the metric was under target. At the time, the autoscaling team might not have had the bandwidth or a clear path forward to address this behavior.

## Why 2026 Changes Everything

With the advancements in Kubernetes' scaling capabilities, particularly with the introduction of more sophisticated metrics and scaling algorithms, this issue could now be revisited. The evolution of the Horizontal Pod Autoscaler (HPA) and the introduction of new features such as improved metric handling and more precise scaling control make it feasible to address this problem.

## Modern Architecture

The modern design would involve re-examining the HPA's scaling logic to ensure it correctly scales down to minReplicas when the metric is under target. This could involve updating the HPA's algorithm to better handle edge cases and ensure smoother scaling. Specifically, the use of more advanced metrics, such as those provided by the Metrics API, and the integration of machine learning-based scaling predictions could enhance the HPA's decision-making process.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | kubernetes, hpa, autoscaling |
| 💀 Year Abandoned | 2019 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
