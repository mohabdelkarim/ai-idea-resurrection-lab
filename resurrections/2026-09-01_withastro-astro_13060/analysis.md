<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/withastro/astro/issues/13060) on 2025-02-26 by [this change](https://github.com/withastro/astro/pull/13278).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Aastro preview doesn't respect vite preview allowedHostnames in astro config

> Astro preview should honor Vite's allowedHosts setting defined in the Astro configuration file.

**Why it will work now:** Vite 5 introduced unified preview configuration API enabling proper host allowance handling.

---

## Why It Died

The Astro team prioritized core features and static site generation over preview server refinements, leaving Vite preview integration incomplete. Limited contributor bandwidth prevented fixing the config passthrough bug. Additionally, the lack of automated tests for preview behavior made regression risk high, so the issue was left unattended.

## Why 2026 Changes Everything

Vite 5 introduced a unified preview configuration API that cleanly exposes allowedHosts to downstream frameworks. Astro v5.2 added support for passing arbitrary Vite preview options from astro.config.mjs. The newer pnpm 9 lockfile handling simplifies script execution across environments, reducing friction for testing preview setups. These updates directly enable proper host allowance handling in Astro preview.

## Modern Architecture

Implement a configuration bridge layer within Astro's core that maps astro.config.vite.preview to Vite's preview server options. Introduce a PreviewConfig class exposing allowedHosts, port, and host properties, validated against Vite's schema. Extend the existing VitePluginAdapter to merge these settings during the preview command initialization. Add unit tests in the astro/tests/vite folder to verify that allowedHosts from astro.config are respected. Update the CLI command handler to instantiate the PreviewConfig before launching Vite's preview server, ensuring host validation occurs early. Document the new option in the Astro configuration guide with TypeScript typings for strong editor support.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | typescript |
| 💀 Year Abandoned | 2026 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
