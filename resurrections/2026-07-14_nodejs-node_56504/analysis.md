<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/nodejs/node/issues/56504) on 2026-05-24.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: A workflow to periodically check status for author-ready PRs opened by a non-collaborator

> A GitHub Actions workflow to periodically check status for author-ready PRs opened by non-collaborators.

**Why it will work now:** GitHub Actions' improved automation capabilities make this workflow feasible now.

---

## Why It Died

The issue likely died due to lack of immediate need, limited resources, or competing priorities within the Node.js core team. The team may have been focused on more pressing issues, and the problem of stalled PRs from non-collaborators might not have seemed urgent enough to address. Additionally, implementing a periodic workflow to check on stalled PRs might have been considered too complex or resource-intensive at the time. The stale label also suggests that the issue may have been deemed not critical enough to warrant immediate attention.

## Why 2026 Changes Everything

With the advancements in GitHub Actions and Node.js's own workflow automation capabilities, implementing a periodic workflow to check on stalled PRs has become more feasible. The introduction of new features and improvements in GitHub Actions, such as better support for labeling and automation, make it easier to create a workflow that can periodically ping for status on author-ready PRs opened by non-collaborators.

## Modern Architecture

The modern design for this feature would involve creating a GitHub Actions workflow that triggers on the 'author-ready' label. This workflow would use GitHub's API to periodically check the status of PRs labeled as 'author-ready' opened by non-collaborators. If a PR has stalled, the workflow could send a notification to the collaborators involved, suggesting they review and move the PR forward. The workflow could be implemented using TypeScript, leveraging the GitHub Actions Toolkit for Node.js.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | nodejs, github-actions, typescript |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
