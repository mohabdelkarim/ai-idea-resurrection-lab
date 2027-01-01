<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/nodejs/node/issues/50963) on 2025-03-23.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: enable corepack by default

> Enable corepack by default for Node.js projects using 'packageManager' in package.json.

**Why it will work now:** Enabling corepack by default solves the problem of inconsistent package manager versions across projects by ensuring developers use the specified.

---

## Why It Died

The feature request to enable corepack by default did not gain traction due to concerns about backwards compatibility and potential disruptions to existing workflows. Node.js maintainers were cautious about changing the default behavior of corepack, which could affect a large number of users. Additionally, there were discussions about alternative solutions, such as using the 'engine' field in package.json, but these did not fully address the problem. The issue lacked a clear champion to push it forward. As a result, the feature request stalled and was abandoned.

## Why 2026 Changes Everything

With the evolution of package management in Node.js, particularly with the introduction of 'packageManager' in package.json, the need for enabling corepack by default has become more pressing. The existence of tools like pnpm and the growing adoption of package managers in the Node.js ecosystem create a favorable environment for this feature. Furthermore, advancements in Node.js's configuration and compatibility mechanisms, such as the 'node:experimental_specifier_resolution' flag, provide a foundation for implementing this feature with minimal disruption.

## Modern Architecture

The modern design for enabling corepack by default involves integrating it closely with the 'packageManager' field in package.json. This could be achieved by introducing a new configuration option or flag that toggles corepack on or off based on the presence and value of 'packageManager'. The implementation would likely involve changes to Node.js's core modules, specifically those responsible for package management and configuration parsing. A key pattern to apply here is the ' Convention over Configuration' principle, making it easier for developers to use corepack without manual configuration.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | node.js, corepack, packagemanager, pnpm |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
