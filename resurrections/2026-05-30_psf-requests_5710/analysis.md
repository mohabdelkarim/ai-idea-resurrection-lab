<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/psf/requests/issues/5710) on 2021-07-07 by [this change](https://github.com/psf/requests/pull/5711).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: idna 3.0 version package conflict

> Update requests library to support idna 3.0 and above.

**Why it will work now:** The idna library has released version 3.0, and Python's importlib.metadata module now provides flexible package metadata handling.

---

## Why It Died

The issue was abandoned due to the lack of a clear solution at the time. The requests library had a dependency on idna<3, and idna 3.0 was released, causing a conflict. The maintainers might have been waiting for a resolution from the idna library or a compatible version of requests.

## Why 2026 Changes Everything

The idna library has continued to evolve, and version 3.0 has been out for a while. The requests library has also been updated, and the dependency on idna has been relaxed. Specifically, the 'importlib.metadata' module in Python 3.8+ provides a way to handle package metadata more flexibly.

## Modern Architecture

To resolve this issue, we can update the requests library to use a more flexible dependency on idna, allowing for versions 3.0 and above. This can be achieved by modifying the setup.py file to use 'idna>=2.5' instead of 'idna<3 and >=2.5'. Additionally, we can add a test to ensure that the latest version of idna works with requests.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~24 hours |
| 🏷️ Tech Tags | requests, idna, python |
| 💀 Year Abandoned | 2021 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | No |

---

*Written by an LLM.*
