<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/streamlit/streamlit/issues/861) on 2026-04-10 by [this change](https://github.com/streamlit/streamlit/commit/1ee6c5d12a0b0ca8d7ade2640d1ab0607c7f7cc3).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Ability to write cookies

> Streamlit should provide built‑in cookie management to persist user authentication across sessions.

**Why it will work now:** The introduction of the Streamlit SessionState API and HTTP‑only cookie support in browsers enables this feature.

---

## Why It Died

The original request required server‑side cookie handling, which Streamlit did not expose in its architecture. Maintaining secure cookie semantics conflicted with the framework's stateless execution model. The core team lacked bandwidth to design a safe API, and community interest remained low compared to UI features. Additionally, early browser SameSite defaults made cross‑origin cookie usage fragile, discouraging implementation.

## Why 2026 Changes Everything

Streamlit now includes the SessionState API and experimental query‑parameter utilities, providing a place to store per‑user data. Python's http.cookies module has been modernised with better SameSite support. Modern browsers enforce consistent SameSite defaults, simplifying secure cookie handling. These changes give a clear integration point for a cookie manager without breaking existing execution semantics.

## Modern Architecture

Introduce a CookieManager class on the server that tracks Set‑Cookie headers per session. Hook the manager into Streamlit's existing SessionState so each user session can read and write cookies via st.experimental_set_cookie and st.experimental_get_cookie. The manager serialises cookie data into the session's state and injects appropriate HTTP headers during the next client response. Validate cookie attributes (Secure, HttpOnly, SameSite) using Python's http.cookies utilities. Provide a thin frontend wrapper that reads document.cookie on the client and syncs changes back to the server via a hidden RPC channel. Ensure backward compatibility by gating the API behind a feature flag and adding comprehensive tests for multi‑domain scenarios.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | python |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
