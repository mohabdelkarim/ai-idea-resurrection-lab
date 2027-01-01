# RFC: Move away from electron

## Summary

This RFC proposes migrating the Visual Studio Code (VSCode) desktop application from the Electron framework to Tauri. This migration aims to improve performance, security, and usability, particularly on low-end devices. The proposal involves leveraging Tauri's Rust-based core for the application shell while maintaining compatibility with the existing TypeScript-based extension framework.

## Motivation

VSCode currently uses Electron, which, despite its popularity, has limitations in terms of performance and security. Electron's architecture, based on Chromium and Node.js, can result in high memory usage and potential security vulnerabilities. In contrast, Tauri, built on Rust and WebAssembly (WASM), offers a more lightweight and secure alternative. Tauri's recent stability improvements and the growing importance of performance and security in desktop applications make this migration timely. By moving to Tauri, VSCode can benefit from improved resource efficiency, enhanced security posture, and a better user experience on lower-end hardware.

## Detailed Design

The migration to Tauri involves several key steps:

1. **Tauri Core Integration**: Replace the Electron shell with Tauri's Rust-based core. This core provides a high-performance, secure foundation for the VSCode application.

2. **Extension API Wrapper**: Develop a Tauri-compatible wrapper for the VSCode extension API. This wrapper must ensure seamless integration with existing extensions, allowing them to function without modification.

3. **TypeScript Extension Support**: Explore using WebAssembly (WASM) to run TypeScript-based extensions within the Tauri context. This approach would provide a secure and performant environment for extensions, leveraging the strengths of both Tauri and the existing extension framework.

4. **Testing and Validation**: Implement comprehensive testing to validate the functionality and performance of VSCode on Tauri. This includes compatibility testing for extensions, performance benchmarks, and security audits.

## Drawbacks

1. **Complexity**: Migrating from Electron to Tauri requires significant changes to the VSCode architecture. This complexity could lead to delays and potential disruptions to the development workflow.

2. **Extension Ecosystem Impact**: Although the proposal includes maintaining compatibility with existing extensions, there is a risk that some extensions might not work as expected or require updates. Effective communication and support will be crucial to mitigate this impact.

3. **Resource Intensive**: The initial development and testing phases will be resource-intensive, requiring substantial investment from the VSCode team and potentially impacting other projects.

## Alternatives

1. **Electron Updates**: Continuously update and optimize Electron to improve performance and security. However, this approach may have limitations given Electron's architecture.

2. **Alternative Frameworks**: Explore other desktop application frameworks that, like Tauri, offer performance and security improvements. This could include Qt or GTK, but these would introduce different complexities and learning curves.

## Unresolved Questions

1. **Performance Comparison**: Detailed performance comparisons between Electron and Tauri for VSCode need to be conducted to quantify the benefits.

2. **Extension Compatibility**: Further investigation is required to ensure the compatibility of the existing extension ecosystem with Tauri and to identify any potential issues.

3. **Resource Allocation**: The exact resources required for the migration, including development time and potential costs, need to be estimated and planned for.

By addressing these questions and challenges, the VSCode team can make an informed decision about migrating to Tauri, potentially leading to a more performant, secure, and user-friendly application.

---

*Drafted by an LLM.*
