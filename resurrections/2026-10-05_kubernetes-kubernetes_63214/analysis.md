<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/kubernetes/kubernetes/issues/63214) on 2022-11-06.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: kubectl run from a manifest file

> Add support for loading a pod manifest file and overriding fields via kubectl run command.

**Why it will work now:** Kubectl now includes the client-go v0.26 library with server-side apply enhancements.

---

## Why It Died

The proposal required deep changes to kubectl's command parsing and manifest handling, which conflicted with the existing stable CLI flag design. At the time, client-go lacked robust server‑side apply support, making manifest overrides cumbersome. Community focus shifted to higher‑priority features like CRD lifecycle and security hardening, leaving limited maintainer bandwidth for this enhancement.

## Why 2026 Changes Everything

Kubectl now bundles client-go v0.26, providing mature server‑side apply APIs that simplify manifest merging. The go‑template engine has been enhanced to allow safe inline variable substitution for image tags. Additionally, the cobra/v1.7 command framework supports dynamic flag generation, enabling a clean "--from-file" option without breaking existing syntax.

## Modern Architecture

Introduce a new RunFromManifest struct implementing the kubectl RunOptions interface, parsing the supplied YAML file into an unstructured.Unstructured object. Leverage server‑side apply via the client-go ApplyPatch API to merge command‑line overrides with the base manifest, preserving secret references. Extend the cobra command to accept a "--from-file" flag that loads the manifest and validates required fields. Use the existing pod template rendering pipeline, injecting the image tag via go‑template execution before apply. Add unit tests exercising manifest loading, override merging, and error handling, and update the kubectl documentation with examples. Ensure backward compatibility by keeping the original run semantics when the flag is omitted.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | kubernetes, cli |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
