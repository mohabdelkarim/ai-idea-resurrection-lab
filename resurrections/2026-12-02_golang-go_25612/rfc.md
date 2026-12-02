# RFC: wasm: re-use //export mechanism for exporting identifiers within wasm modules

1. Summary
Enable Go's //export directive to specify arbitrary symbols to be exported from a WebAssembly (WASM) module, not just the default `run` entry point. The proposal introduces an ExportConfig structure in the wasm backend, extends the //export parser to capture user‑provided export names, and leverages the new linker API introduced in Go 1.22 to emit Export entries. The change is fully backward compatible: when no custom export configuration is present the existing behaviour (exporting `run`) is preserved.

2. Motivation
The Go toolchain currently hard‑codes the export of a single `run` function for wasm modules. Users who need to expose additional Go functions to JavaScript, other wasm modules, or host environments must resort to work‑arounds such as calling `syscall/js` or writing glue code in JavaScript. This limits Go's viability for larger wasm‑centric projects and makes it difficult to interoperate with emerging standards like WASI.

Since Go 1.22 the compiler includes a linker API (`cmd/compile/internal/wasm/linker`) that allows callers to define arbitrary export entries. Additionally, the `golang.org/x/wasm/tools` library provides high‑level manipulation of name and export sections. TinyGo has demonstrated a pattern where //export directives are reused for custom wasm exports. Bringing this capability into the main Go compiler will:
- Reduce friction for developers building Go‑WASM libraries.
- Align Go with other languages that support fine‑grained wasm exports.
- Enable better reuse of existing //export tooling (cgo‑style documentation, vet checks, etc.).

3. Detailed Design
a. Data Structure
   ```go
   type ExportConfig struct {
       ExportName string // name to appear in the wasm export section
       FuncName   string // Go identifier (must be //export‑annotated)
   }
   ```
   ExportConfig instances are collected per package during SSA construction.

b. Parser Extension
   The //export comment parser in `cmd/compile/internal/ssa` is extended to accept an optional `wasm:"name"` tag, e.g.:
   ```go
   //export MyFunc //wasm:"my_custom_export"
   func MyFunc() {}
   ```
   If the tag is omitted, ExportName defaults to FuncName.

c. Compiler Flag
   The go toolchain adds a new flag `-wasm-export=funcName=exportName` that can be passed via `go build -ldflags`. The flag populates ExportConfig entries for the current package.

d. Backend Integration
   In `cmd/compile/internal/wasm/linker.go`, a new method `AddExport(cfg ExportConfig)` creates an `Export` entry using the existing name‑section handling. The linker iterates over all ExportConfig objects collected from the package and emits them before finalizing the module.

e. Toolchain Changes
   - `cmd/go/internal/work/build.go` forwards the `-wasm-export` flag to the compiler.
   - `cmd/compile/internal/wasm/export_test.go` adds unit tests verifying that the export section contains the expected names and that calling the exported function from JavaScript works.
   - Documentation in `src/cmd/go/doc.go` is updated with a new "WASM Export Directives" section.

f. Backward Compatibility
   If no ExportConfig is provided, the linker retains its current behavior of exporting `run`. Existing codebases continue to compile unchanged.

4. Drawbacks
- Slight increase in compiler complexity: the SSA pass now tracks an additional mapping and the linker must validate that exported functions have compatible signatures (no unsupported parameters).
- Potential for name collisions if multiple packages export the same name; the linker will emit an error, requiring developers to coordinate export names.
- Build‑time overhead is minimal but non‑zero due to extra parsing of flags and comment tags.

5. Alternatives
- **Separate Export File**: Introduce a `.wasmexport` file listing mappings. This avoids comment parsing but adds a new file type and requires developers to maintain two sources of truth.
- **Post‑link Editing**: Use an external tool (e.g., wasm‑opt) to inject exports after compilation. This keeps the compiler unchanged but introduces an extra step and can break reproducible builds.
- **Only JavaScript Glue**: Encourage all custom exports to be written in JS. This sidesteps compiler changes but defeats the purpose of native Go‑WASM libraries.

Each alternative either adds operational complexity or reduces the ergonomics that the //export directive already provides.

6. Unresolved Questions
- How should the compiler handle export of functions that capture Go pointers? Should we reject such exports at compile time or rely on runtime checks?
- Do we need to support re‑exporting of imported symbols (i.e., forwarding host functions) via the same mechanism?
- Should we provide a way to specify export visibility (e.g., `export_name:internal`) for future module‑level encapsulation?
- Impact on cross‑compilation caches: will the addition of ExportConfig invalidate existing build caches for packages that previously built without custom exports?
- Should we allow multiple export names for the same Go function (aliasing) via repeated //export comments?

Addressing these questions will be part of the implementation iteration and may result in minor adjustments to the design.

---

*RFC generated by Resurrection Bot 🧬*
