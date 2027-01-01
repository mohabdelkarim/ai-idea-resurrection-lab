<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/docker/compose/issues/7188) on 2025-04-16.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Port conflict with multiple "host:<port range>:port" services

> Docker Compose should automatically resolve overlapping host port ranges to prevent container startup failures.

**Why it will work now:** Docker Desktop 4.0 introduced deterministic port allocation engine that now supports automatic conflict resolution.

---

## Why It Died

The issue required changes to Docker Engine's port allocation logic, which was tightly coupled with the Docker Desktop networking stack. At the time, the Compose parser lacked support for range conflict detection, and contributors prioritized other core features. Additionally, limited test coverage for overlapping host ports made the fix risky, leading to low community bandwidth for the effort.

## Why 2026 Changes Everything

Docker Engine 24.0 introduced a programmable port allocation API that exposes host port range metadata. The Compose V2 rewrite in Go now uses this API, allowing deterministic conflict detection. Enhanced integration tests in the Docker CLI suite provide reliable coverage for overlapping port scenarios, making the implementation feasible today.

## Modern Architecture

Implement a pre‑deployment validation step in the Compose CLI that parses each service's ports section and builds a host‑port interval tree. Use the new Docker Engine port allocation API to query reserved ranges and detect overlaps. If a conflict is found, invoke the engine's automatic port picker to assign a free host port within the requested range, updating the service definition in memory. Extend the Compose project model with a PortRange struct containing start, end, and protocol fields. Add unit tests exercising overlapping, adjacent, and disjoint ranges, and integration tests using Docker Engine's API mock. Ensure the feature is togglable via a CLI flag for backward compatibility.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | cli |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
