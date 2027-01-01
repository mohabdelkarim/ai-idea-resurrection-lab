# RFC: Add support for Bluetooth for web extensions

1. Summary
Add native WebBluetooth API support to VS Code web extensions. The proposal introduces a Bluetooth permission type, a WebBluetoothProvider in the extension host, and a TypeScript wrapper around Chromium's WebBluetooth implementation. Manifest schemas are updated, UI prompts added, and integration tests created. This enables extensions to discover, connect to, and communicate with Bluetooth Low Energy (BLE) peripherals directly from the VS Code web environment.

2. Motivation
VS Code extensions increasingly need to interact with external hardware (e.g., IoT dev boards, BLE sensors, custom keyboards). Currently only WebUSB is exposed, forcing developers to implement native node modules or rely on platform‑specific binaries, which defeats the portability promise of web extensions. Electron 30 now ships Chromium 119 with a stable, permission‑aware WebBluetooth API, and VS Code's 2026 refactor introduced a unified permission service. The OS Bluetooth stacks (Windows, macOS, Linux) have converged on standardized GATT APIs, making cross‑platform implementation feasible. Providing first‑class Bluetooth support will broaden the extension ecosystem, attract hardware‑focused developers, and align VS Code with modern web standards.

3. Detailed Design
* **Extension Manifest**: Extend `contributes.permissions` schema to accept "bluetooth". The manifest validator will enforce that only web extensions can request this permission.
* **Permission Service**: Add `BluetoothPermission` enum to `ExtensionPermissions`. UI layer will display a modal asking: "Allow <extension> to access Bluetooth devices?" with a persistent allow/deny toggle.
* **WebBluetoothProvider**: New class in `src/vs/workbench/api/common` mirroring `WebUSBProvider`. It registers with the extension host, receives `navigator.bluetooth` calls from the sandboxed extension context, and forwards them to the `BluetoothAdapter`.
* **BluetoothAdapter**: Thin wrapper around Chromium's `navigator.bluetooth` (available only in the web build). Exposes methods `requestDevice`, `connectGATT`, `readCharacteristic`, `writeCharacteristic`, and event emitters for `gattserverdisconnected`.
* **TypeScript API**: Declare `vscode.bluetooth` namespace with interfaces `BluetoothDevice`, `BluetoothRemoteGATTServer`, etc., matching the Web Bluetooth spec but scoped to the VS Code extension host.
* **Web Build Flags**: Add `--enable-experimental-web-platform-features` and `--enable-web-bluetooth` to the Electron command line for the web version of VS Code.
* **Testing**: Implement a mock Bluetooth stack in `src/test/browser/mockBluetooth.ts`. Integration tests will simulate device discovery, connection, and data transfer using the mock.
* **Documentation & Samples**: Update the Extension API guide with a "Bluetooth" chapter and provide a sample extension that reads temperature from a BLE sensor.

4. Drawbacks
* **Security Surface**: Exposing Bluetooth increases attack vectors; careful permission handling and sandboxing are required.
* **Platform Variability**: Although OS stacks are standardized, some legacy hardware may not fully support BLE GATT, leading to inconsistent behavior.
* **Performance Overhead**: The additional provider layer introduces minimal latency, but high‑frequency data streams could be impacted.
* **Maintenance Burden**: Keeping up with Chromium's evolving WebBluetooth spec will require periodic updates.

5. Alternatives
* **Native Node Module Bridge**: Continue using node‑native Bluetooth libraries (e.g., noble). This retains full control but breaks web‑extension portability and requires separate builds for each platform.
* **WebUSB Only**: Encourage developers to use WebUSB for all peripherals. Not feasible for BLE devices that lack a USB interface.
* **External Helper Application**: Ship a companion desktop app that proxies Bluetooth to extensions via IPC. Increases installation friction and defeats the goal of a pure web experience.

6. Unresolved Questions
* How should revocation of the Bluetooth permission be handled at runtime? Should active connections be terminated immediately?
* What UI/UX guidelines are needed for displaying device selection dialogs to avoid phishing‑style attacks?
* Should we expose any additional Bluetooth features (e.g., advertising, scanning filters) beyond the core GATT API?
* How will the mock Bluetooth framework simulate device disconnections and error conditions for robust testing?
* What telemetry, if any, should be collected to monitor Bluetooth usage without violating user privacy?

---

*Drafted by an LLM.*
