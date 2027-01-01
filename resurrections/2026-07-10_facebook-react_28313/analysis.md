<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/facebook/react/issues/28313) on 2025-01-16 by [this change](https://github.com/react/react/pull/30774).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: eslint-plugin-react-hooks & "Flat Config" (ESLint 9)

> Add a preset object for ESLint 9 flat config to eslint-plugin-react-hooks.

**Why it will work now:** ESLint 9's flat config and plugin migration guides now provide a clear path for implementation.

---

## Why It Died

The issue was not actively pursued due to the lack of immediate technical blockers and the need for ESLint and eslint-plugin-react-hooks compatibility updates.

## Why 2026 Changes Everything

ESLint 9's flat config format is now stable, and community plugins like eslint-plugin-jsdoc provide convenient wrappers, making it feasible to add a preset object to eslint-plugin-react-hooks.

## Modern Architecture

To implement this feature, we can add a 'flat/recommended' preset object to eslint-plugin-react-hooks, similar to other plugins. This object will export a flat configuration that includes the recommended rules and settings for React Hooks. The implementation will involve creating a new configuration file, updating documentation, and ensuring compatibility with ESLint 9.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | react, eslint, typescript |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | No |

---

*Written by an LLM.*
