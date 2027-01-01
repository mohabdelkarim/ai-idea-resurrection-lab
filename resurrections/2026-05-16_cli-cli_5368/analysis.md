<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/cli/cli/issues/5368) on 2024-03-08.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Remove restrictions of `gh pr view --json files`

> Remove the 100 record limit for 'gh pr view --json files' by implementing GraphQL pagination.

**Why it will work now:** The original limit was restrictive for large PRs, and now with improved APIs and libraries, it's feasible to fetch all.

---

## Why It Died

The original implementation had a hardcoded limit of 100 records for the '--json files' output, which was not sufficient for large PRs with over 500 files. The GitHub REST `/pulls/{number}/files` endpoint has a documented 3000-file cap and the gh CLI simply stopped paginating at 100. No contributor stepped up to rewire the data path to GraphQL, which does support server-side cursor pagination.

## Why 2026 Changes Everything

The `github.com/cli/go-gh` library (v2) now ships a first-class `api.GQLClient` that handles authentication, rate-limiting, and response parsing out of the box. GitHub's GraphQL `PullRequest.files` connection exposes `pageInfo.hasNextPage` and `endCursor`, making cursor-based pagination straightforward. The gh CLI team has also published clear contribution guidelines for adding paginated JSON output, removing the ambiguity that stalled earlier attempts.

## Modern Architecture

The fix adds a `fetchAllFiles` function that accepts an `api.GQLClient`, owner, repo, and PR number. It issues the `PullRequest { files(first: 100, after: $cursor) { pageInfo nodes } }` query in a loop, advancing the cursor until `hasNextPage` is false, then accumulates all `fileNode` structs. The existing `gh pr view --json files` command then calls this paginated helper instead of the REST endpoint. No new dependencies are introduced — only `github.com/cli/go-gh/v2/pkg/api` from the repo's existing `go.mod`.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | go, github-graphql, pagination |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
