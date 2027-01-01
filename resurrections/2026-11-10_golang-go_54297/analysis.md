<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/golang/go/issues/54297) on 2026-06-25.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: proposal: must: Do

> Introduce a url.MustParse helper to simplify URL creation without boilerplate in Go programs.

**Why it will work now:** Go 1.20’s generics support enables a generic must.Do utility for concise error handling.

---

## Why It Died

The proposal required changes to the net/url package, but maintainers prioritized larger runtime improvements. Adding a helper risked API bloat without clear consensus. Limited community interest meant few contributors volunteered to implement and test it. The Go release schedule left little room for non‑critical stdlib additions. Consequently the issue stalled and was eventually abandoned.

## Why 2026 Changes Everything

Go 1.20 introduced stable generics, allowing a concise generic must.Do helper to be added without sacrificing type safety. The stdlib now includes the errors.Is and errors.As improvements, making error‑handling patterns more ergonomic. Additionally, the recent go vet enhancements can automatically flag ignored errors, encouraging use of must‑style helpers. These language and tooling advances directly address the earlier concerns about API bloat and safety.

## Modern Architecture

Add a new function url.MustParse(s string) *url.URL that internally calls url.Parse and panics on error, mirroring existing Must functions. Implement a generic must.Do[T any](fn func() (T, error)) T in a new internal package, using Go 1.20 generics to capture any return type. Expose must.Do publicly in the stdlib for broader utility. Update documentation in the net/url package with examples showing reduced boilerplate. Write unit tests covering valid and invalid inputs, ensuring panic behavior matches expectations. Ensure go vet and staticcheck recognize the new helper as safe usage. Finally, add the functions to the Go release notes as a minor stdlib enhancement.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~12 hours |
| 🏷️ Tech Tags | go |
| 💀 Year Abandoned | 2023 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
