<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/rails/rails/issues/35501) on 2020-08-13.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Actioncable Webpacker compilation issues with Rails 6 in production

> Fix ActionCable asset compilation in production by updating the Webpacker integration for Rails 6 apps.

**Why it will work now:** Webpacker 6 upgrade and Rails 7 import‑map support now resolve the production compilation conflict.

---

## Why It Died

The issue required deep changes to the Webpacker integration, which the Rails core team prioritized elsewhere. At the time, Webpacker 5 lacked a stable production compilation path for ActionCable assets. The maintainers lacked bandwidth to coordinate with the JavaScript ecosystem's rapid evolution. Community contributions were sparse, and the problem was reproduced only in specific Heroku setups, limiting its urgency. Consequently the ticket stalled and was eventually closed.

## Why 2026 Changes Everything

Webpacker 6 introduces deterministic asset hashing and improved production builds, eliminating the _typeof conflict. Rails 7's built‑in import‑map support provides a native way to load ActionCable without relying on the @rails/actioncable npm package. Modern Node LTS versions (>=18) and updated Yarn 3 resolve earlier module resolution bugs. The esbuild integration now offers an alternative fast bundler that handles the ActionCable source correctly. These tools together make the original compilation issue straightforward to address.

## Modern Architecture

Create a dedicated ActionCableWebpackerAdapter class that hooks into the Rails asset pipeline, using Webpacker 6's compile hooks. The adapter reads the ActionCable JavaScript source, applies Babel preset-env targeting modern browsers, and ensures the _typeof helper is correctly polyfilled. Replace the legacy consumer.js import with an import‑map entry generated at compile time, falling back to the npm package only if needed. Introduce a configuration object in config/initializers/action_cable.rb to toggle between Webpacker and import‑map modes. Write comprehensive RSpec integration tests that simulate production asset compilation on Heroku and verify the generated bundle contains the correct function definitions. Update documentation and provide a rake task to validate the production build locally.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | javascript |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
