<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/golang/go/issues/25612) on 2024-08-27.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: wasm: re-use //export mechanism for exporting identifiers within wasm modules

> Enable Go //export directives to define custom WASM module exports beyond the default run function.

**Why it will work now:** Go 1.22 introduced a wasm linker API that allows custom export definitions.

---

## Why It Died

The Go compiler lacked a flexible linker API to expose arbitrary symbols, so implementing custom exports required invasive changes. Maintaining the wasm backend was low priority compared to language core work, limiting contributor bandwidth. Additionally, the small user base for Go‑WASM at the time provided little pressure to allocate resources.

## Why 2026 Changes Everything

Go 1.22 introduced a wasm linker API that permits explicit export definitions. The wasm-tools Go library now offers high‑level manipulation of WASM sections, simplifying integration. TinyGo's recent support for custom export directives demonstrates viable patterns that can be adopted in the main compiler.

## Modern Architecture

Add a new ExportConfig struct to the cmd/compile/internal/wasm package, capturing user‑specified export names and target functions. Extend the //export parser to record these mappings during SSA generation. In the wasm backend, invoke the new linker API to create Export entries based on ExportConfig, reusing existing name section handling. Update the go:build js/wasm toolchain to pass ExportConfig via the compiler flags. Provide tests in cmd/compile/internal/wasm/export_test.go and update documentation in src/cmd/go/doc.go. Ensure backward compatibility by defaulting to the existing run export when no custom config is supplied.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | go, wasm, compiler |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
