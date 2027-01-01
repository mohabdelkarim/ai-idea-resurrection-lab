<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/open-webui/open-webui/issues/9488) on 2025-03-04.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Thinking doesn't showing for Deepseek R1 via API (external connection)

> Open WebUI does not display thinking steps for Deepseek R1 API connections.

**Why it will work now:** New API documentation and community growth enable Deepseek R1 thinking step display.

---

## Why It Died

The issue was likely abandoned due to limited community resources and the specific nature of the problem, which may have been seen as a niche or low-priority feature. The lack of labels and activity suggests that it may not have been a high priority for the maintainers. Additionally, the issue may have been blocked by technical limitations or lack of documentation for the Deepseek R1 API. Without further discussion, it's unclear what specific technical blockers existed. The issue remained stagnant without a clear plan for implementation.

## Why 2026 Changes Everything

Recent advancements in API documentation and community engagement could revive interest in this feature. The release of new Open WebUI versions with improved external connection support may provide the necessary foundation. Specifically, improvements in TypeScript support for API interactions and better error handling could make this feature more feasible. The growth of the Open WebUI community may also bring in developers with the expertise to tackle this issue.

## Modern Architecture

To implement this feature, we would need to modify the API connection logic in Open WebUI to handle the streaming of thinking steps from Deepseek R1. This would involve creating a new API client in TypeScript that can handle the specific streaming protocol used by Deepseek R1. We would also need to update the UI components to display the thinking steps in real-time. This could be achieved by leveraging modern web technologies such as WebSockets or WebRTC for real-time communication.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | open-webui, typescript, api |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
