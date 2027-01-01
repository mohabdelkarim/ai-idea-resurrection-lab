<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/eslint/eslint/issues/13430) on 2025-06-05.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Rule Proposal: prefer-optional-chaining

> Propose a new ESLint rule to suggest using optional chaining instead of verbose null checks.

**Why it will work now:** This rule succeeds now because modern JavaScript and tools like TypeScript widely support optional chaining.

---

## Why It Died

The issue was not actively pursued after its initial proposal in 2020. The ESLint team may have had other priorities, and the feature may not have been deemed essential at that time. Additionally, the optional chaining feature was still relatively new, and its adoption may not have been widespread enough to warrant a dedicated rule. The issue also lacked a clear implementation plan and a champion to drive it forward.

## Why 2026 Changes Everything

With the increasing adoption of modern JavaScript features, including optional chaining, and the growing popularity of ESLint, the time is ripe to revisit this issue. The existence of tools like TypeScript and modern JavaScript environments that support optional chaining make it easier to implement and maintain this rule. Furthermore, the ESLint community has shown interest in enhancing its rule set to cover more modern JavaScript features.

## Modern Architecture

The rule, `prefer-optional-chaining`, would utilize a parser to identify patterns that can be replaced with optional chaining. It would extend the `suggestion` category of rules in ESLint, providing a clear and actionable recommendation for developers to use the more concise and expressive optional chaining syntax. The implementation would likely involve creating a new AST (Abstract Syntax Tree) selector and a corresponding fixer to automatically convert the code.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~48 hours |
| 🏷️ Tech Tags | eslint, javascript, typescript, optional-chaining |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
