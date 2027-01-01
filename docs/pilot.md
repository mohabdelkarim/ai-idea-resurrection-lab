# Can a contributor decide what to investigate next?

Pilot review, 31 December 2026. These are editorial screening decisions. Only the React report has passed the full citation and model review pipeline. Maintainer approval is still unknown.

| Request | Evidence | Decision and smallest useful experiment |
|---|---|---|
| [React #6436](https://github.com/react/react/issues/6436) | [React 17 decision](https://github.com/react/react/issues/19651#issuecomment-676477249) covered passive defaults. Current [React DOM docs](https://react.dev/reference/react-dom/components/common) describe onWheel as a function. | Keep for investigation. Compare cancellation in nested handlers and a native listener, recording versions. A new JSX object syntax is a proposal. |
| [Prettier #4708](https://github.com/prettier/prettier/issues/4708) | [Ignore documentation](https://prettier.io/docs/ignore) describes a separate file. A [collaborator linked related discussions](https://github.com/prettier/prettier/issues/4708#issuecomment-397859783). | Defer implementation. Compare a fixture project using .prettierignore with a config override in both CLI and editor. Check related decisions before proposing a single-file option. |
| [TypeScript #14833](https://github.com/microsoft/TypeScript/issues/14833) | The author describes an observation, with no request to constrain the type system. [Maintainer context](https://github.com/microsoft/TypeScript/issues/14833#issuecomment-2090828817) concerns the cost of type generation. | Reject as a feature request despite popularity. A separate editor performance report would need a small reproducible example and timing data. |
| [Ollama #1005](https://github.com/ollama/ollama/issues/1005) | Last upstream activity on 29 December 2026, despite an older local snapshot. | Exclude before model calls. Revisit only when the inactivity threshold is met again. |

## Four-week evaluation

For each weekly cycle record the run URL, outcome, successful refresh count, checked publications and corrections. Keep private traffic results outside the public repository. At the same time each week, record the rolling GitHub traffic window separately from site visits. Never add overlapping unique visitor counts. In Search Console check the project sitemap, case canonical URL, index coverage and impressions when access is available.

The register emits local browser events named `lab:metric` with a category of `register_view`, `case_view` or `source_click`. It stores and sends nothing. Connect an approved aggregate collector before interpreting event counts. Mark unavailable measurements as unknown. Exclude test sessions. Compare sessions reaching a case and a primary source with sessions opening a case.

### Private local records

Run `python scripts/pilot.py snapshot` with an authenticated GitHub CLI from the repository root on the same weekday each week. The report in `.pilot/report.md` lists the last seven complete UTC days of repository views alongside the unique visitors for the full window supplied by GitHub. It includes the latest scheduled run in the week and individual job outcomes. Repeating the command on the same UTC date updates one snapshot.

Only when measured over those seven days, pass counts with `--pages-visits`, `--case-views`, `--source-clicks`, `--search-impressions` and `--corrections`. Leave inaccessible counts blank by omitting those flags. Reporting is local. Never stage the private data directory.

## Contributor test

Invite five contributors only with permission. Start on the register without hints. Ask each participant to identify a request, find evidence of what changed, and explain whether they would investigate further. Stop after two minutes. Record anonymous task time, source accuracy, decision quality and the first obstacle. A justified decision to stop counts as success.

After each real session, run `python scripts/pilot.py session SLOT SECONDS --source correct --decision justified --obstacle none` with the observed values. Use slots 1 through 5 once each. Other choices include `incorrect`, `unsupported` and obstacles `navigation`, `understanding`, `value` or `other`. Keep participant identities out of the report. Use `python scripts/pilot.py report` to rebuild it offline.

After four cycles, check whether at least three reviewed cases span two projects, every publication passed its checks and four participants out of five reached a defensible decision. If readers cannot differentiate evidence from proposed work, revise the report before widening distribution. A five-person study is qualitative.

## Portfolio copy

I built a Python pipeline that finds long-quiet GitHub requests and checks quotations against the original discussions. After auditing 213 earlier reports, I separated unchecked entries, added live eligibility checks and built a reproducible offline demo.
