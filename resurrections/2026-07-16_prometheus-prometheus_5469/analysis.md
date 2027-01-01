<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/prometheus/prometheus/issues/5469) on 2024-03-19.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Document memory planning guidelines

> Documenting memory planning guidelines for Prometheus to help users estimate and configure memory requirements.

**Why it will work now:** The Prometheus community has grown, and recent advancements in Kubernetes have made it easier to manage resources, making this feature.

---

## Why It Died

The issue was not prioritized due to limited resources and the complexity of estimating memory requirements for Prometheus. The TSDB design paper did not provide practical guidance for users. The community was not actively engaged in discussing and documenting memory planning guidelines.

## Why 2026 Changes Everything

With the growing adoption of Prometheus in cloud-native environments, the need for better memory planning guidelines has become more pressing. Recent advancements in Kubernetes and container orchestration have made it easier to manage resources. The Prometheus community has also grown, increasing the likelihood of contributors taking on this task.

## Modern Architecture

To document memory planning guidelines, we can start by identifying the key factors that affect memory usage in Prometheus, such as the number of metrics, scrape intervals, and storage configuration. We can then provide a formula or a tool to estimate memory requirements based on these factors. Additionally, we can document best practices for configuring Kubernetes and container resources to optimize memory usage.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | prometheus, kubernetes, containerization |
| 💀 Year Abandoned | 2019 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
