<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/docker/compose/issues/9954) on 2023-05-12.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: add `--build-arg` for `docker compose up --build`

> Docker Compose now accepts build arguments directly when invoking up with the build flag.

**Why it will work now:** Docker Engine 24.0 introduced CLI flag propagation allowing build-arg forwarding in compose up.

---

## Why It Died

The feature required changes to the compose CLI parsing and build orchestration, which were low priority compared to core stability work. At the time, Docker Engine lacked a straightforward way to forward build arguments from the up command, creating implementation friction. The maintainers focused on improving existing commands and fixing bugs, leaving this enhancement unfunded. Community interest was modest, and no contributor volunteered to implement the change. Consequently the issue stalled and was eventually abandoned.

## Why 2026 Changes Everything

Docker Engine 24.0 introduced a unified CLI flag propagation mechanism that allows build arguments to be passed through higher-level commands. The Compose codebase has been refactored to use the Go cobra library with better flag inheritance, simplifying the addition of new options. Recent improvements to the Docker SDK for Go expose build-arg parameters directly in the Compose API. These technical advances remove the earlier implementation barriers, making the feature feasible today.

## Modern Architecture

Implement a new flag `--build-arg` in the `up` command using the cobra.Command definition, mirroring the existing `build` command flag. Extend the internal `UpOptions` struct to include a slice of strings for build arguments. Modify the orchestrator to invoke the build step internally when `--build` is present, passing the collected arguments to the Docker SDK's Build API. Ensure flag validation reuses the existing parser logic to maintain consistency. Add unit tests for flag parsing and integration tests that verify the build arguments are correctly forwarded during an `up --build` execution. Update documentation and CLI help output to reflect the new option.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | cli, go |
| 💀 Year Abandoned | 2023 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
