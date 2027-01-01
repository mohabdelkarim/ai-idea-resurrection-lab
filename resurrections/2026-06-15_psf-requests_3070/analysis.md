<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/psf/requests/issues/3070) on 2024-05-20.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Consider making Timeout option required or have a default

> Add a default or required timeout value to the requests library to prevent hanging requests.

**Why it will work now:** Python's async/await stabilisation and growing use of async libraries make explicit timeouts more feasible.

---

## Why It Died

The issue was abandoned due to discussions being redirected to other closed issues, and the community not prioritizing a default timeout value or making it required.

## Why 2026 Changes Everything

With Python's growing emphasis on asynchronous programming and the introduction of async/await syntax, making timeouts more explicit aligns with modern practices. Additionally, the 'asyncio' and 'trio' libraries have matured, providing better support for timeout handling.

## Modern Architecture

Implementing a default timeout or making it required could involve modifying the Session class and the request function to accept a timeout parameter. This could be achieved by introducing a new parameter with a default value, similar to how other libraries like aiohttp handle timeouts. The timeout could be implemented using a context manager to ensure it is properly cleaned up.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | requests, python, timeout |
| 💀 Year Abandoned | 2016 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
