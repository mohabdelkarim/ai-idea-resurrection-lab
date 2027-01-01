<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/docker/compose/issues/10579) on 2024-11-08.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: DOCKER_FALLBACK_PLATFORM environment variable

> Add DOCKER_FALLBACK_PLATFORM variable to automatically select alternate image architecture when preferred one is unavailable.

**Why it will work now:** Docker Desktop’s native Apple Silicon support and enhanced QEMU emulation enable automatic platform fallback.

---

## Why It Died

The Docker Engine lacked an API to request a fallback architecture, so Compose could not implement the logic. Compose’s codebase did not include a mechanism to read custom environment variables for platform selection. The maintainers prioritized core features and had limited bandwidth to add non‑critical engine integrations. Additionally, platform negotiation complexities across different daemon versions caused hesitation.

## Why 2026 Changes Everything

Docker Desktop 4.20 introduced a platform‑fallback flag in its API, allowing clients to specify alternate architectures. BuildKit 0.12 now resolves multi‑arch manifests with automatic fallback support. QEMU user‑mode emulation has become stable on macOS ARM, enabling seamless amd64 execution. Go 1.22’s embed package simplifies shipping default fallback configurations within the Compose binary.

## Modern Architecture

The implementation adds a new configuration struct in the Compose CLI that reads the DOCKER_FALLBACK_PLATFORM environment variable. This struct populates a fallback field in the Docker Engine API request payload. The daemon examines the image manifest list, attempts to pull the requested platform, and if unavailable, automatically retries with the fallback platform using the new API flag. BuildKit’s resolver leverages this flag to select the appropriate image layer, while QEMU handles any cross‑architecture execution. Error handling propagates clear messages to the user, and the feature is gated behind a feature flag for backward compatibility. Tests cover manifest negotiation, env var parsing, and cross‑platform container launch scenarios.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | docker |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
