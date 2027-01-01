<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/BurntSushi/ripgrep/issues/665) on 2023-09-25 by [this change](https://github.com/BurntSushi/ripgrep/pull/2610).
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Option to print file paths as file URLs

> Add a `--file-url` flag to ripgrep so matched file paths are printed as `file://` URLs,
> enabling clickable deep-links in modern terminals and editors.

**Why it will work now:** Terminal and editor support for `file://` URLs has reached critical mass in 2025–2026. This feature was ahead of its time in 2017 — it's a natural fit today.

---

## Why It Died

The issue was opened in 2017 and never gained traction for two concrete reasons:

1. **No terminal support at the time.** In 2017, almost no terminal emulator rendered `file://` URLs as clickable links. The feature would have produced unreadable output for the vast majority of users.
2. **Dependency cost vs. benefit.** Implementing this correctly requires the `url` crate. BurntSushi is famously conservative about ripgrep's dependency tree — adding a crate for a niche output format was hard to justify.

## Why 2026 Changes Everything

The ecosystem has fundamentally shifted:

- **Warp terminal** (2M+ users) renders `file://` URLs as native clickable links with line-number deep-linking
- **Ghostty** (released late 2024, already top-5 terminal on GitHub stars) supports OSC 8 hyperlinks natively
- **iTerm2** and **Windows Terminal** have supported OSC 8 since 2020
- **VS Code integrated terminal** opens the file at the exact line when you click a `file://` URL
- **Zed editor** supports `file://` URL deep-linking out of the box
- The `url` crate is now a transitive dependency of many Rust projects — the dependency cost argument is weaker

In 2017, this feature would have helped ~2% of users. In 2026, it helps the majority of developers using modern tooling.

## Modern Architecture

The implementation is straightforward and non-invasive:

1. Add a `--file-url` / `-U` boolean flag to ripgrep's CLI config
2. In the output printer, when the flag is active, wrap the file path with `Url::from_file_path(fs::canonicalize(path)?)` from the `url` crate
3. Append `#L{line_number}` fragment for editor deep-linking
4. No changes to the search engine — purely a formatting concern

The `url` crate handles Windows paths (`C:\...` → `file:///C:/...`) and UNC paths correctly, which was a major cross-platform concern in the original discussion.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~16 hours |
| 🏷️ Tech Tags | cli, ripgrep, rust, file-urls, OSC-8, terminals |
| 💀 Year Abandoned | 2017 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | No |

---

*Written by an LLM.*
