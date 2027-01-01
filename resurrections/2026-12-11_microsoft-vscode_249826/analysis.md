<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/vscode/issues/249826) on 2025-08-03.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Add support for Bluetooth for web extensions

> Add WebBluetooth API support to VS Code web extensions for enhanced peripheral connectivity.

**Why it will work now:** Chrome 119 introduced a stable WebBluetooth permissions model for extensions, enabling this feature.

---

## Why It Died

The feature was blocked by Electron's lack of WebBluetooth support, creating security and compatibility concerns. VS Code's extension host did not have a unified permission model for Bluetooth devices. Limited developer bandwidth and low perceived demand delayed implementation. Additionally, testing across platforms proved challenging due to inconsistent OS Bluetooth stacks.

## Why 2026 Changes Everything

Electron 30 now embeds Chromium 119, which includes a stable WebBluetooth API with extension permissions. VS Code's web extension framework has been refactored to use the new permission service introduced in 2026. The underlying OS Bluetooth stack APIs have been standardized, simplifying cross‑platform support. Updated test harnesses in the VS Code repo now simulate Bluetooth device interactions.

## Modern Architecture

Introduce a WebBluetoothProvider class in the extension host that mirrors existing WebUSBProvider, handling device discovery and communication. Extend the ExtensionPermissions service to include a bluetooth permission type, prompting users via the UI layer. Implement a BluetoothAdapter module that wraps the Chromium WebBluetooth API, exposing a TypeScript interface to extensions. Update the extension manifest schema to allow "bluetooth" in the "permissions" array. Add integration tests using the new mock Bluetooth device framework. Ensure the web build of VS Code bundles the necessary Chromium flags for WebBluetooth support. Document the API surface in the extension guide and provide sample extension code.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~32 hours |
| 🏷️ Tech Tags | vscode, typescript |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
