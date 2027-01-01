<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/rails/rails/issues/38767) on 2020-09-03.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: [guides] Explain how to use Webpacker for Javascript, or mention it exists

> Add Webpacker usage documentation to Rails guides, covering asset pipeline integration and Yarn requirements.

**Why it will work now:** Rails 7 introduced jsbundling-rails and esbuild, deprecating Webpacker and changing JavaScript asset handling.

---

## Why It Died

The issue lingered without priority because Rails core maintainers focused on evolving the JavaScript tooling, shifting from Webpacker to newer solutions like jsbundling-rails. Documentation updates were low on the roadmap compared to code changes. Community contributors with documentation bandwidth were scarce, leading to the issue being left stale.

## Why 2026 Changes Everything

Rails 7's official adoption of jsbundling-rails and esbuild provides a clear migration path away from Webpacker, prompting renewed interest in documenting the transition. The emergence of importmap-rails and updated Yarn 3 tooling simplifies JavaScript runtime setup, making it easier to explain current requirements. Modern documentation generators like mdBook and the Rails Guides build pipeline have improved support for embedding code examples and asset diagrams.

## Modern Architecture

Create a new section in the Rails Guides under "JavaScript and Asset Management" that references the jsbundling-rails gem and outlines when to use Webpacker versus the newer bundlers. Include a decision matrix class that maps asset types to recommended pipelines, using a simple data structure (e.g., a YAML file) to drive the content. Leverage the existing Guides::Renderer to inject the new markdown files, ensuring they are processed by the same build system. Add cross-links from the Asset Pipeline guide to the JavaScript guide, using the Guides::LinkHelper for consistent navigation. Provide code snippets that demonstrate Yarn 3 installation and the required Node runtime, referencing the official Yarn documentation. Finally, update the Getting Started guide to include a checklist item for verifying the JavaScript runtime, using the existing Checklist component.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | javascript |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | No |
| 📋 Has RFC | No |

---

*Written by an LLM.*
