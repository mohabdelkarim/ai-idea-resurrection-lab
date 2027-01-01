# AI Idea Resurrection Lab

[![CI](https://github.com/mohabdelkarim/ai-idea-resurrection-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/mohabdelkarim/ai-idea-resurrection-lab/actions/workflows/ci.yml)

Find a long-quiet GitHub request, see what has already changed, and decide whether to build a small experiment. A weekly workflow rechecks upstream status. New analyses are started by hand and read by a person before they are merged.

**[Browse the register](https://mohabdelkarim.github.io/ai-idea-resurrection-lab/)** · [Run offline](#run-it-yourself) · [Workflow history](https://github.com/mohabdelkarim/ai-idea-resurrection-lab/actions/workflows/daily-resurrection.yml)

## Latest

### [Webpack without bundling for server-side compilation](https://mohabdelkarim.github.io/ai-idea-resurrection-lab/cases/2027-01-01_webpack-webpack_5866/)

`webpack/webpack`, historical interest 6/10, 2027-01-01. [Original issue](https://github.com/webpack/webpack/issues/5866)

Server code that finds files by path, such as database migrations, breaks when everything is bundled.

## Highest historical interest among open requests

| Idea | Repo | Interest |
|---|---|:---:|
| [Support Passive Event Listeners](https://mohabdelkarim.github.io/ai-idea-resurrection-lab/cases/2026-12-22_react-react_6436/) | `react/react` | 8/10 |
| [Webpack without bundling for server-side compilation](https://mohabdelkarim.github.io/ai-idea-resurrection-lab/cases/2027-01-01_webpack-webpack_5866/) | `webpack/webpack` | 6/10 |

## Numbers

| Sourced analyses | Still open upstream | Repos | Checked PoCs | Archive |
|:---:|:---:|:---:|:---:|:---:|
| 2 | 2 | 2 | 0 | 213 |

## Quick tour

Read the [passive event listeners analysis](resurrections/2026-12-22_react-react_6436/analysis.md), then compare the proposed behavior with the original thread.

<details>
<summary>Preview AI Idea Resurrection Lab</summary>

![AI Idea Resurrection Lab interface](.github/tour.jpg)

</details>

To follow new software releases alongside long-running requests, read [NexusFeed](https://github.com/mohabdelkarim/NexusFeed).

## How it works

1. **Scan.** Search 56 well-known repositories for open issues with 20+ positive reactions and no activity for 12 months.
2. **Re-check.** Read a fresh issue snapshot before triage. Check status, activity and positive reactions again.
3. **Collect sources.** The issue, a sample of popular, recent and project-member comments from the first and last pages, merged pull requests that mention it, the repository facts and the dependency files.
4. **Triage.** Drop requests that were already delivered, declined or are not a concrete feature.
5. **Write.** An LLM (gpt-oss-120b on Groq) drafts the analysis from those sources only.
6. **Verify.** Require distinct quotes that match the cited text after normalizing case, whitespace, punctuation and Markdown. Flag recognized technologies and versions absent from the source bundle. A second model call then reviews the draft for unsupported claims.
7. **Check optional code.** Ideas that fit in one dependency-free file get a proof of concept, published only if it passes a syntax or compile check. It is never run.

The **historical interest score** weights positive reactions at 60%, comments at 20% and repository stars at 20%, each on a log scale ([scoring.py](scripts/scoring.py)).

**Limits.** Quote checks prove that a source says something, not that the conclusion drawn from it is right. Designs and hour estimates are model output. Past attention cannot establish current demand. Check the latest release and maintainer decisions before contributing.

## The archive

The first 213 write-ups (May to December 2026) came from an earlier version of this pipeline. An audit in December 2026 found that it scanned *closed* issues and let the model write from memory, so many of its ideas were not abandoned and some claims are wrong.

- 105 were closed upstream as completed, 27 of them by a linked commit or merged PR
- 107 were closed as not planned
- 112 of 146 PoC files passed their last recorded syntax or compile check

They stay online with a warning and their real upstream status, and count toward nothing above.

## Run it yourself

```bash
python -m pip install -r requirements.txt
python scripts/demo.py    # open _demo/index.html
pytest -q
ruff check scripts tests
python scripts/site_generator.py --out _site
```

The demo replays a synthetic issue and fixed model responses without credentials or network access after installation. Use Python 3.12. To run live, copy `.env.example` to `.env`, set the two keys, and run `python scripts/runner.py`. This modifies local publication files and consumes provider quota.

PoC checks use `tsc`, `go` and `rustc` when installed. See [CONTRIBUTING.md](CONTRIBUTING.md) for the pipeline rules.

---

## Engineering notes

The first audit found a selection error and unsupported claims. The current pipeline separates legacy data, checks fresh issue snapshots and preserves the previous refresh when analysis fails. See the [pilot decisions](docs/pilot.md) and [report a correction](https://github.com/mohabdelkarim/ai-idea-resurrection-lab/issues/new?template=correction.yml).

## Author

Built by [Mo Abdelkarim](https://github.com/mohabdelkarim), software engineer ([LinkedIn](https://www.linkedin.com/in/mohamed-abdelkarim-56771b316/)). I also write [AI Tool Drop](https://mohaabdelkarim.gumroad.com/l/ai-tool-drop), a free weekly newsletter that tests one AI tool per issue.

This file is generated. Last updated 2027-01-01. Released under the [MIT License](LICENSE).

## Scheduled runs

The scheduled workflows run only in this repository. They commit under my account with a `PUSH_TOKEN` secret, and nothing is pushed if the token is missing or belongs to someone else.

To use them in a fork, put your own repository, login and name in the `if:` lines of the workflows and in `.github/owner-git.sh`. Then add a `PUSH_TOKEN` that can write to the repository and read your email addresses.
