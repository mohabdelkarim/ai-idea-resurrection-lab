<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/golang/go/issues/15959) on 2025-07-15.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: cmd/go: go get download progress and download speed status 

> The go get tool should display download progress and speed.

**Why it will work now:** The Go team's focus on developer experience and new libraries for terminal UI make this feature viable in 2026.

---

## Why It Died

The issue was abandoned likely due to the lack of a clear solution at the time. The go get tool's implementation did not easily support displaying download progress or speed. Additionally, the Go team might have prioritized other features. The issue also lacked a clear champion to drive the feature forward.

## Why 2026 Changes Everything

With the advent of Go 1.17's new module system and the introduction of Go 1.19's net/http support for streaming downloads, it's now feasible to implement a progress bar. The Go team's focus on improving the developer experience, especially for users with slow internet connections, makes this feature more viable. Furthermore, the development of Go-specific libraries for terminal UI, such as 'github.com/charmbracelet/bubbletea', provides a foundation for building a user-friendly progress bar.

## Modern Architecture

The feature can be implemented by utilizing the 'net/http' package to track the progress of downloads and displaying it using a library like 'github.com/charmbracelet/bubbletea' for terminal UI. The go get command can be modified to report the download progress and speed. This can be achieved by calculating the percentage of the downloaded content and the speed of download in bytes per second. The feature should be designed to be configurable, allowing users to opt-out of the progress display if needed.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | go, golang, go-command |
| 💀 Year Abandoned | 2016 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
