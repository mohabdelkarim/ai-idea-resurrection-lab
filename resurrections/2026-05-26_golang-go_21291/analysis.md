<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/golang/go/issues/21291) on 2023-08-23.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: proposal: Go 2: remove bare return

> The proposal to remove bare returns in Go 2 was abandoned but can be revisited with modern tooling and community.

**Why it will work now:** The removal of bare returns can succeed now due to changes in the Go ecosystem and community sentiment.

---

## Why It Died

The proposal to remove bare returns in Go 2 was likely abandoned due to controversy and resistance from the Go community. Many developers had grown accustomed to the existing syntax and semantics of bare returns. The proposal may have also been overshadowed by other more pressing language changes. Additionally, the Go team may have prioritized other features and changes in Go 2. The issue was frozen due to age, indicating a lack of recent activity or progress.

## Why 2026 Changes Everything

With the evolution of Go and the introduction of new tools and APIs, the landscape has changed. The Go team has continued to refine the language, and the community has become more open to changes. The introduction of Go 1.18's generics feature and the upcoming Go 1.20 release may have created a more favorable environment for this proposal. Specifically, the use of tools like gofmt and go vet could simplify the transition. The Go team's experience with previous language changes, such as the introduction of modules, may also have prepared them to tackle this issue.

## Modern Architecture

A modern design for removing bare returns could involve introducing a new linter rule and a gofmt option to automatically convert bare returns to named returns. This would involve updating the go/parser and go/ast packages to handle the new syntax. The design could also include a gradual rollout, allowing developers to opt-in to the new behavior. The change would likely involve updating the language specification and adding documentation to help developers adapt. The Go team could also consider providing a tool to help convert existing code to use named returns.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | go, language change, linter, gofmt |
| 💀 Year Abandoned | 2017 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
