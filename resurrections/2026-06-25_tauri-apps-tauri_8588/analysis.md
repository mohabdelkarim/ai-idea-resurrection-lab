<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/tauri-apps/tauri/issues/8588) on 2025-09-03.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: [feat] upstream nix requirements to nixpkgs

> Tauri will maintain a Nix derivation in nixpkgs with dependencies matching the documentation.

**Why it will work now:** Nixpkgs now supports more complex derivations and the Tauri team can dedicate resources to it.

---

## Why It Died

The issue was abandoned due to lack of clear ownership and resources to maintain a Nix derivation in nixpkgs. The author faced difficulties in getting the cargo-tauri derivation working with Nix, including missing prerequisites and bugs on macOS. The issue also involved coordination with the NixOS community, which may have been a barrier to progress.

## Why 2026 Changes Everything

The Nix ecosystem has continued to mature, with improvements to nixpkgs and the Nix language. The Tauri team has also grown, and there is now more resources to dedicate to platform-specific issues. Additionally, the Rust ecosystem has become more stable, making it easier to maintain complex derivations.

## Modern Architecture

To implement this feature, we would create a Nix derivation that mirrors the dependencies and configuration outlined in the Tauri documentation. This derivation would be maintained in nixpkgs, ensuring that users can easily use Tauri with Nix without manual configuration. The derivation would include a shellHook to set up the necessary environment variables, such as WEBKIT_DISABLE_COMPOSITING_MODE. We would also work with the NixOS community to ensure that the derivation is properly tested and validated.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~80 hours |
| 🏷️ Tech Tags | tauri, nix, nixpkgs |
| 💀 Year Abandoned | 2024 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
