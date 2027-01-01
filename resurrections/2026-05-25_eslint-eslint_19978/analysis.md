<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/eslint/eslint/issues/19978) on 2025-10-04.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Change Request: Show a reminder when errors are suppressed

> ESLint should optionally show reminders when errors are suppressed to improve visibility of tech debt.

**Why it will work now:** This feature succeeds now because it enhances developer awareness of suppressed errors without reintroducing noise.

---

## Why It Died

The issue died due to lack of engagement and priority, possibly because it was not deemed critical enough to address immediately. The feature request, although useful, might have been overshadowed by more pressing concerns in ESLint's development roadmap. Additionally, implementing this feature required balancing the need for visibility of suppressed errors with the desire to minimize noise and preserve the silent suppression flow. The proposed solution needed more discussion and refinement to align with ESLint's existing design and user expectations.

## Why 2026 Changes Everything

The landscape has changed with advancements in TypeScript and JavaScript tooling. Modern tools like GitHub Copilot, Kite, and others have raised the bar for developer experience. ESLint can leverage these advancements to provide more intuitive and user-friendly features. Specifically, the proposed reminder feature for suppressed errors aligns well with current trends in code analysis and tech debt management, making it more feasible and appealing now.

## Modern Architecture

The modern design for this feature could involve integrating it with ESLint's existing diagnostic system, possibly using the `LintResult` object to include metadata about suppressed errors. A new `SuppressionsReminder` class could be introduced, which would process lint results and emit informational diagnostics when suppressed errors are detected. This could be opt-in via a `--remind-suppressions` flag or a configuration option. The design should ensure that the reminders do not interfere with the existing error reporting or affect the exit codes.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | eslint, typescript, code-analysis, tech-debt |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
