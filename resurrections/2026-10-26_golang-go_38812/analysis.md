<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/golang/go/issues/38812) on 2025-03-26.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: cmd/go: "package … is not in GOROOT" is confusing in module mode when the package would exist in GOPATH mode

> The go command should indicate when a go.mod file overrides GOPATH in its error messages.

**Why it will work now:** Go modules became the default build system in Go 1.16, changing module vs GOPATH behavior.

---

## Why It Died

The Go team focused on larger language and runtime improvements, leaving command‑line ergonomics lower priority. Adding context to error messages required changes across several internal packages, increasing review overhead. Limited maintainer bandwidth and the perception that the issue affected a niche workflow delayed its implementation.

## Why 2026 Changes Everything

Go 1.21 introduced richer module diagnostics in the cmd/go tool, and the internal/modload package now exposes explicit module‑vs‑GOPATH detection APIs. The errlist package provides structured error formatting that can include custom context. These additions make it straightforward to augment the error message with go.mod information without invasive changes.

## Modern Architecture

Implement a new function in cmd/go/internal/modload that checks for a go.mod file in the current workspace and returns a flag indicating module mode override. Extend the existing error construction path in cmd/go/internal/work to accept an optional module‑override context string. Update the error template in cmd/go/internal/errlist to include a placeholder for this context, rendering "package … is not in GOROOT (module mode overrides GOPATH)" when appropriate. Add unit tests in cmd/go/internal/modload_test covering scenarios with and without go.mod files. Ensure the change is gated behind the go1.21+ build tag to maintain compatibility with older releases.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 9/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | go |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
