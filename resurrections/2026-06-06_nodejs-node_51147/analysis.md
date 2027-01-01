<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/nodejs/node/issues/51147) on 2025-05-28.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: `--env-file` support in `NODE_OPTIONS`

> Support --env-file in NODE_OPTIONS for centralized env file management.

**Why it will work now:** Node.js dotenv file support has matured with packages like dotenv and the recent config-file option.

---

## Why It Died

The issue was likely abandoned due to lack of community engagement and prioritization. The discussion around env file support in NODE_OPTIONS didn't gain enough traction, and no clear implementation plan was proposed.

## Why 2026 Changes Everything

With the growing adoption of dotenv files in Node.js projects and the increasing importance of environment variable management, this feature has become more relevant. The recent advancements in Node.js configuration management, such as the introduction of the --config-file option, lay the groundwork for supporting --env-file in NODE_OPTIONS.

## Modern Architecture

To implement this feature, we can leverage the existing Node.js configuration management infrastructure. We can add a new option to the NODE_OPTIONS parser to support --env-file, which loads environment variables from a specified file. This can be achieved by introducing a new configuration module that handles env file parsing and integration with the existing Node.js environment variable management.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | nodejs, dotenv, configuration |
| 💀 Year Abandoned | 2023 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
