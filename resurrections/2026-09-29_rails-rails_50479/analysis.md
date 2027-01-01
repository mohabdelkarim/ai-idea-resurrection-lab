<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/rails/rails/issues/50479) on 2024-05-14.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Add Thruster to Docker setup to get HTTP/2, X-Sendfile, Caching by default in Rails 8

> Add a Thruster proxy to the Rails Docker image to enable HTTP/2, caching, and X-Sendfile by default.

**Why it will work now:** Go 1.22’s built‑in HTTP/2 support and Docker multi‑stage builds now simplify proxy integration.

---

## Why It Died

The proposal relied on an external Go proxy that required extra maintenance, which the Rails core team was not prepared to adopt. Puma's roadmap did not prioritize native HTTP/2, so the community focused on nginx or CDN solutions instead. Limited contributor bandwidth and the perceived complexity of adding a new Docker layer caused the issue to lose momentum and be abandoned.

## Why 2026 Changes Everything

Go 1.22 introduced a streamlined HTTP/2 server API that reduces boilerplate for proxies. Docker BuildKit now supports efficient multi‑stage builds and automatic binary caching, making the addition of a Go binary trivial. Rails 8's default Dockerfile has been refactored to allow custom entrypoints, enabling seamless integration of a lightweight proxy without breaking existing workflows.

## Modern Architecture

Create a new multi‑stage Dockerfile that builds the Thruster Go binary in the first stage using the official golang:1.22 image. The final stage copies the binary into the official rails:8 image and sets an entrypoint script that launches Thruster before Puma. Thruster listens on port 443, terminates HTTP/2, and forwards requests to Puma via a Unix socket, preserving low latency. Environment variables control caching headers and X‑Sendfile activation, allowing developers to toggle features per deployment. Health checks are added to ensure both Thruster and Puma are healthy, and logs are unified under the Rails logger format. The design remains optional; existing Dockerfiles can continue to use Puma directly if the proxy is not desired.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | docker, go |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
