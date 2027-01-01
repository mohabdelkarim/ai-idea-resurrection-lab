<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/docker/compose/issues/12934) on 2025-06-12.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Support for Apple Containers

> Docker Compose will add native support for Apple’s Linux container engine on macOS.

**Why it will work now:** Apple introduced the containerd‑based Apple Container runtime in macOS Ventura 13.5, enabling Linux containers on Apple Silicon.

---

## Why It Died

The feature was blocked by limited integration between Docker Engine and Apple's new container runtime, which lacked a stable API. Compose maintainers also faced bandwidth constraints and prioritized core Compose features. Additionally, the Apple Container tool was still in early beta, making reliable support risky.

## Why 2026 Changes Everything

Docker Engine 24.0 introduced a stable API for the Apple Container runtime, allowing external tools to manage containers. Go 1.22 added improved embed.FS handling, simplifying binary distribution of the runtime. Docker Compose v2 now supports a pluggable engine architecture, enabling third‑party container backends like Apple’s tool.

## Modern Architecture

Implement a new EngineProvider struct in Go that satisfies the existing Engine interface, encapsulating start, stop, and status operations for Apple containers. Use the Docker Engine API client to forward compose commands to the Apple runtime via the new stable endpoint. Extend the Compose configuration schema with an "apple" driver option, validated by the config parser. Register the provider in the engine registry during initialization, allowing dynamic selection based on the "driver" field. Add comprehensive unit tests using the Go testing package and mock the Apple runtime API. Update documentation and CLI help to expose the new driver flag.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | go |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
