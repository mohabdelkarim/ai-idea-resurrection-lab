<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/Comfy-Org/ComfyUI/issues/12985) on 2026-04-26.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Feedback on update frequency and stability

> ComfyUI should adopt a stable release channel to reduce breaking changes for active users.

**Why it will work now:** The rise of CI/CD pipelines with GitHub Actions for Python packages enables automated stability testing.

---

## Why It Died

The maintainers prioritized rapid feature delivery over stability, lacking automated regression testing for custom nodes. Community contributors were few, so comprehensive compatibility checks never materialized. Frequent desktop app updates introduced breaking changes without a dedicated stable channel. The project lacked CI pipelines to enforce backward compatibility, leading to user frustration and eventual stagnation of this feedback.

## Why 2026 Changes Everything

GitHub Actions now provides robust CI/CD pipelines for Python projects, enabling automated testing of node compatibility on each commit. Tools like pytest and tox allow extensive unit and integration test suites to run across multiple environments. Semantic-release can automate stable version bumps based on test results. Pre-commit hooks enforce code quality before merges, and Docker containers ensure reproducible test environments, all addressing the original blockers.

## Modern Architecture

Introduce a dedicated 'stable' branch that only receives merges after passing a full compatibility test suite. Implement a CI workflow using GitHub Actions that runs pytest integration tests against the most popular custom nodes on each PR. Use a plugin manifest with version constraints to detect breaking API changes. Deploy semantic-release to automatically publish patched versions when tests succeed, providing users with a predictable update channel. Offer a fallback mechanism in the desktop app to lock to the last known stable release. Document the new release policy and provide migration guides for custom node developers.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | python |
| 💀 Year Abandoned | 2026 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
