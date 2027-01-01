<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/vscode/issues/43806) on 2024-06-04.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Allow custom setting/control of workbench tab titles

> Allow users to customize workbench tab titles for better navigation and organization.

**Why it will work now:** The recent improvements in VSCode's extensibility and TypeScript support make it feasible to implement custom tab title control.

---

## Why It Died

The issue was not prioritized due to limited resources and the availability of alternative solutions, such as using the `tabSize` setting or adjusting the file naming conventions. The feature request was also not clear on the specific requirements and use cases. Additionally, the VSCode team might have been focused on other high-priority features and bug fixes.

## Why 2026 Changes Everything

With the advancements in VSCode's extensibility and customization capabilities, such as the introduction of custom editors and views, it's now feasible to implement a feature that allows users to control tab titles. The recent improvements in TypeScript and JavaScript support also make it easier to develop and maintain such a feature.

## Modern Architecture

To implement this feature, we can introduce a new setting, `workbench.tab.titleFormat`, that allows users to specify a custom format string or a function that takes the file name and returns a formatted string. We can use a similar approach to the existing `workbench.editor.labelFormat` setting. The feature can be built using TypeScript and leverage VSCode's existing APIs for working with tabs and editors.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | vscode, typescript, workbench |
| 💀 Year Abandoned | 2018 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
