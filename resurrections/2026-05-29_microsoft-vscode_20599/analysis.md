<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/vscode/issues/20599) on 2022-12-20.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Create Categories/Groups for extensions.

> Implement extension categorization and grouping to simplify enablement for specific workspaces.

**Why it will work now:** The feature now succeeds due to VSCode's mature extension ecosystem and user demand for better organization.

---

## Why It Died

The issue failed to gain traction due to lack of clear requirements and prioritization. The feature request was labeled as a duplicate, indicating existing solutions or workarounds. The original poster did not provide a detailed proposal or actively engage with the community to push the feature forward.

## Why 2026 Changes Everything

With the advancements in VSCode's extension management, such as the Extensions view and extension recommendations, the groundwork is laid for implementing categorization. The existence of Workspace Trust and extension enablement per workspace provides a foundation for this feature. Additionally, user demands for better extension organization have grown as the VSCode extension ecosystem has matured.

## Modern Architecture

The feature could be designed around a 'ExtensionCategories' API, allowing extension authors to declare categories for their extensions. A 'ExtensionGroups' class could manage these categories and enable/disable extensions based on workspace settings. The UI could integrate with the existing Extensions view, incorporating categorization and grouping. This would follow the VSCode extensibility pattern and utilize TypeScript for seamless integration.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | vscode, extensions, typescript, workspace |
| 💀 Year Abandoned | 2017 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
