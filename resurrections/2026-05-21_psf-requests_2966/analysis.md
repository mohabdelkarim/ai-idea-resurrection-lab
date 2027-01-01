<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/psf/requests/issues/2966) on 2024-05-19.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Consider using system trust stores by default in 3.0.0.

> Use system trust stores by default in requests library for improved security and compliance.

**Why it will work now:** The requests library can now leverage system trust stores for enhanced security and compliance, thanks to advancements in certitude and.

---

## Why It Died

The issue died due to lack of consensus on using system trust stores versus certifi's bundle, and the complexity of implementing certitude across all platforms.

## Why 2026 Changes Everything

With advancements in tools like certitude and the Python cryptography library, and the increasing importance of security and compliance, the time is ripe to revisit this issue.

## Modern Architecture

We can design a system where the requests library checks for the presence of certitude or a similar library on the system and uses it to generate the trust store. If not present, it falls back to certifi's bundle. This approach leverages the Adapter pattern and allows for easy swapping of trust store implementations.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | python, cryptography, certifi, trust-store |
| 💀 Year Abandoned | 2016 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
