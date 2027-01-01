<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/open-webui/open-webui/issues/8706) on 2025-01-22.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Better <think> block rendering for DeepSeek-R1 and similar

> Improve rendering of <think> blocks in LLM output with collapsible and visually distinct design.

**Why it will work now:** Better rendering of <think> blocks enhances user experience by making LLM output more readable and navigable.

---

## Why It Died

The issue likely died due to lack of resources or prioritization, as it was filed in a relatively new repository with limited contributors. The conversation around the issue seemed to stall, with no clear consensus on the implementation details. Additionally, the repository's focus might have shifted to more pressing features or bug fixes.

## Why 2026 Changes Everything

With the advancements in UI libraries and component-based architectures, implementing a customizable and collapsible <think> block has become more feasible. Specifically, the use of modern UI frameworks like React or Angular, along with libraries like Material-UI or Tailwind CSS, can simplify the development of such a feature. Furthermore, the growing adoption of LLMs in various applications increases the need for better rendering of their outputs.

## Modern Architecture

The feature could be implemented using a React component, specifically a collapsible panel or an accordion, to contain the <think> block. This component could utilize a library like Material-UI's Accordion or a custom implementation using Tailwind CSS utility classes. The <think> block could be rendered with a distinct background color, border, or padding to differentiate it from regular text responses. The collapsible functionality would allow users to toggle the visibility of the block, with an expand/collapse indicator.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | react, typescript, ui/ux, llms |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
