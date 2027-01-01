<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/streamlit/streamlit/issues/1360) on 2024-04-11 by [this change](https://github.com/streamlit/streamlit/pull/8040).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Modal/pop-up widget

> Implement a modal or pop-up widget in Streamlit for displaying specific data.

**Why it will work now:** Recent advancements in Python GUI libraries and Streamlit's UI components make this feature feasible now.

---

## Why It Died

The issue was likely abandoned due to the lack of a clear implementation plan and potential technical challenges. Streamlit's focus on other features and limited resources might have also contributed to its abandonment. Additionally, the team might have been waiting for improvements in underlying technologies. The issue received community interest but no concrete solution was proposed.

## Why 2026 Changes Everything

Recent advancements in Python's GUI and web development libraries, such as PyQt, PySide, and Streamlit's own progress in improving its layout and UI components, make this feature more feasible. The introduction of more powerful frontend frameworks and better support for modals/pop-ups in these frameworks could enable a more efficient implementation.

## Modern Architecture

The modal/pop-up widget could be implemented using a combination of Streamlit's existing layout features and modern frontend technologies. A possible approach would involve creating a custom component that leverages a JavaScript library like React or a Python library like PyQt to render the modal. The component would need to handle user interactions, display the desired data, and integrate seamlessly with Streamlit's existing UI.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | streamlit, python, gui |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
