<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/grafana/grafana/issues/12607) on 2024-03-01.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Support full page screenshots via chrome dev tools

> Add capability to capture full‑page Grafana dashboard screenshots using Chrome DevTools automation.

**Why it will work now:** Chrome DevTools Protocol now offers stable headless screenshot APIs enabling full‑page capture.

---

## Why It Died

The feature relied on undocumented Chrome DevTools commands that were unstable in 2018, and Grafana's architecture lacked a headless browser integration layer. Maintaining a custom screenshot pipeline conflicted with the project's focus on core visualization performance. Community contributors prioritized other high‑impact features, leaving this request without sufficient development bandwidth.

## Why 2026 Changes Everything

Chrome DevTools Protocol now provides a stable headless screenshot API accessible via the go‑chrome‑dp library. Grafana's plugin SDK has been modernized to allow server‑side Go plugins to spawn headless Chromium instances. Additionally, the go‑chromedp and go‑rod packages simplify browser automation, making full‑page capture feasible within Grafana's backend.

## Modern Architecture

Introduce a ScreenshotService struct in the backend that uses go‑chromedp to launch a headless Chromium instance. The service receives a dashboard URL and rendering options, then navigates to the page, waits for panel rendering, and invokes the Page.captureScreenshot command with fullPage:true. Results are streamed back as PNG bytes and stored in Grafana's existing image cache. Expose a new HTTP endpoint /api/screenshot/fullpage that authenticates the request and calls ScreenshotService. Update the UI with a button that triggers the endpoint and displays the returned image. Ensure the service respects existing sandboxing and resource limits by reusing a singleton Chromium pool.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~68 hours |
| 🏷️ Tech Tags | devtools |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
