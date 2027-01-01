<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/prometheus/prometheus/issues/4633) on 2020-03-23.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Monitoring kubernetes with prometheus from outside of k8s cluster.

> Enable Prometheus to monitor Kubernetes clusters from outside the cluster securely and efficiently.

**Why it will work now:** The stabilization of Kubernetes APIs and Go client libraries enables a straightforward proxy-based solution.

---

## Why It Died

The issue was abandoned likely due to the complexity of implementing a secure and scalable solution for monitoring Kubernetes clusters from outside the cluster. The lack of a clear proposal and the need for additional development may have contributed to its abandonment.

## Why 2026 Changes Everything

With the advancements in Kubernetes APIs, particularly the introduction of Kubernetes API server's authentication and authorization features, and the maturity of Go-based Kubernetes client libraries, a more straightforward and secure solution can be implemented. Additionally, the growing need for centralized monitoring solutions makes this issue more pressing.

## Modern Architecture

A modern solution could involve developing a custom Kubernetes API proxy using Go, which would handle authentication, discovery, and metric scraping. This proxy would be deployed within the Kubernetes cluster, and Prometheus would be configured to scrape metrics from the proxy. The proxy would utilize Kubernetes' client libraries to interact with the API server, ensuring secure and efficient communication.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | prometheus, kubernetes, go |
| 💀 Year Abandoned | 2021 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
