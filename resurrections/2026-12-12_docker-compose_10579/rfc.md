# RFC: DOCKER_FALLBACK_PLATFORM environment variable

Summary
-----
Add a new environment variable `DOCKER_FALLBACK_PLATFORM` to Docker Compose. When set, Compose will include a fallback platform in the image pull request to the Docker Engine. If the preferred platform image is unavailable, the daemon will automatically retry using the fallback platform, allowing seamless execution of multi‑arch containers on heterogeneous hosts. The feature is gated behind a CLI flag `--fallback-platform` and defaults to the value of the environment variable.

Motivation
----------
Developers increasingly run mixed‑architecture environments (e.g., Apple Silicon Macs pulling amd64 images). Prior to Docker Engine 24.0, a client could request only a single platform; if that variant was missing, the pull failed, forcing manual image selection or rebuilding. Docker Desktop 4.20 introduced a platform‑fallback flag in the Engine API, and BuildKit 0.12 added manifest‑list resolution that respects this flag. Without a Compose‑level integration, users must manually edit `docker-compose.yml` or invoke `docker run --platform`. An explicit, declarative fallback mechanism reduces friction, improves CI/CD reliability, and aligns Compose with the underlying Engine capabilities.

Detailed Design
---------------
1. **Configuration Struct** – Extend `compose/types/config.go` with `type PlatformFallback struct { Preferred string; Fallback string }`. The struct is populated during CLI initialization.
2. **Env‑var Parsing** – In `compose/cli/flags.go`, read `DOCKER_FALLBACK_PLATFORM`. If set, split on `:` to obtain `<preferred>:<fallback>`; if only one value is supplied it is treated as the fallback for the default platform (`linux/amd64`). Validation ensures the values are valid OCI platform strings.
3. **CLI Flag** – Add `--fallback-platform` (shorthand `-F`) that overrides the env‑var. The flag is part of the `docker compose up` and `docker compose pull` command sets.
4. **Engine Request** – When Compose constructs a `ContainerCreate` or `ImagePull` request, it now includes a new field `FallbackPlatform` in the JSON payload, matching the Engine API spec (`fallback_platform`). The field is omitted if no fallback is configured.
5. **Engine Behaviour** – The daemon, upon receiving `fallback_platform`, first attempts to pull the requested platform. If the manifest list lacks that variant, it automatically retries with the fallback platform, returning the pulled image ID to the client.
6. **BuildKit Integration** – BuildKit’s resolver reads the flag and selects the appropriate layer set without additional network round‑trips.
7. **Error Handling** – If both platforms are unavailable, Compose returns an error that includes both platform identifiers for easier debugging.
8. **Feature Gate** – The new behaviour is behind the experimental flag `compose.experimental.fallback-platform` to preserve backward compatibility. The default is disabled for Engine versions <24.0, where the flag is ignored.
9. **Testing** – Add unit tests for env‑var parsing, flag precedence, and API payload generation. Integration tests spin up a local daemon with a curated multi‑arch manifest repository to verify automatic fallback.

Drawbacks
--------
* **Engine Dependency** – The feature only works with Engine 24.0+; older daemons will ignore the field, potentially causing silent fallbacks that users may not expect.
* **Increased Complexity** – Adding another platform negotiation path introduces more code paths, raising the maintenance burden and the risk of subtle bugs in manifest resolution.
* **Potential Security Surface** – Automatic fallback could pull images from unexpected architectures, which might have different default users or capabilities. Users must be aware of the security implications.

Alternatives
-----------
1. **Manual Platform Specification** – Instruct users to edit `docker-compose.yml` with a `platform:` key per service. This is already possible but requires per‑service changes and does not provide a global fallback.
2. **CLI Wrapper Script** – Provide a thin wrapper that attempts a pull on the preferred platform and, on failure, retries with a fallback. This external approach lacks tight integration with the Engine and cannot propagate the fallback to BuildKit during builds.
3. **Compose Plugin** – Implement the fallback as a separate Compose plugin rather than core code. While modular, plugin discovery adds runtime overhead and complicates distribution.

Unresolved Questions
-------------------
* **Version Negotiation** – How should Compose behave when the daemon reports that the `fallback_platform` flag is unknown? Should it silently ignore, warn, or abort?
* **Multiple Fallbacks** – Would there be demand for a chain of fallbacks (e.g., amd64 → arm64 → ppc64le)? The current design supports only a single fallback.
* **Security Policy Integration** – Should Compose consult Docker Content Trust or a user‑provided policy before pulling a fallback image?
* **Telemetry** – Is there a need to emit metrics about fallback usage to help developers understand adoption patterns?

---

*RFC generated by Resurrection Bot 🧬*
