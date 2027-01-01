# AI Idea Resurrection Lab

[![CI](https://github.com/mohabdelkarim/ai-idea-resurrection-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/mohabdelkarim/ai-idea-resurrection-lab/actions/workflows/ci.yml)
[![Weekly run](https://github.com/mohabdelkarim/ai-idea-resurrection-lab/actions/workflows/daily-resurrection.yml/badge.svg)](https://github.com/mohabdelkarim/ai-idea-resurrection-lab/actions/workflows/daily-resurrection.yml)

Popular feature requests that are still open on GitHub and that nobody has touched for a year. Each week the lab picks one, reads the thread and the project's dependencies, and publishes a write-up with its sources.

**[Browse the register](https://mohabdelkarim.github.io/ai-idea-resurrection-lab/)**

## Latest

### [Support Passive Event Listeners](resurrections/2026-12-22_react-react_6436/analysis.md)

`react/react`, demand 8/10, 2026-12-22. [Original issue](https://github.com/react/react/issues/6436)

Adding a general passive option remains relevant to give developers fine‑grained control over event behavior.

## Numbers

| Sourced analyses | Still open upstream | Repos | Compiled PoCs | Archive |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 1 | 1 | 0 | 213 |

## Quick tour

Read the [passive event listeners analysis](resurrections/2026-12-22_react-react_6436/analysis.md), then compare the proposed behavior with the original thread.

<details>
<summary>Preview AI Idea Resurrection Lab</summary>

![AI Idea Resurrection Lab interface](.github/tour.jpg)

</details>

To follow new software releases alongside long-running requests, read [NexusFeed](https://github.com/mohabdelkarim/NexusFeed).

## How it works

1. **Scan.** Search 56 well-known repositories for open issues with 20+ reactions and no activity for 12 months.
2. **Re-check.** Ask GitHub whether the issue is still open right before the analysis.
3. **Collect sources.** The issue, its most supported and latest comments, merged pull requests that mention it, the repository facts and the dependency files.
4. **Triage.** Drop requests that were already delivered, declined or are not a concrete feature.
5. **Write.** An LLM (gpt-oss-120b on Groq) drafts the analysis from those sources only.
6. **Verify.** Code, not the model, checks the draft. Quotes must appear word for word in the cited source, and known technologies or version numbers that no source mentions cause a rejection. A second model call then reviews the draft for unsupported claims.
7. **Compile.** Ideas that fit in one dependency-free file get a proof of concept, published only if it passes a syntax or compile check. It is never run.

The **demand score** is arithmetic, not opinion: reactions 60%, comments 20%, stars 20%, each on a log scale ([scoring.py](scripts/scoring.py)).

**Limits.** Quote checks prove that a source says something, not that the conclusion drawn from it is right. Designs and hour estimates are model output. Treat a write-up as a starting point for reading the thread.

## The archive

The first 213 write-ups (May to December 2026) came from an earlier version of this pipeline. An audit in December 2026 found that it scanned *closed* issues and let the model write from memory, so many of its ideas were not abandoned and some claims are wrong.

- 105 were closed upstream as completed, 27 of them by a linked commit or merged PR
- 107 were closed as not planned
- 112 of 146 PoC files pass today's syntax or compile check

They stay online with a warning and their real upstream status, and count toward nothing above.

## Run it yourself

```bash
cp .env.example .env    # set GITHUB_TOKEN and GROQ_API_KEY
pip install -r requirements.txt
python scripts/runner.py
```

```bash
pytest -q
ruff check scripts tests
python scripts/site_generator.py --out _site
```

PoC checks use `tsc`, `go` and `rustc` when installed. See [CONTRIBUTING.md](CONTRIBUTING.md) for the pipeline rules.

---

## Author

Built by [Mo Abdelkarim](https://github.com/mohabdelkarim), software engineer ([LinkedIn](https://www.linkedin.com/in/mohamed-abdelkarim-56771b316/)). I also write [AI Tool Drop](https://mohaabdelkarim.gumroad.com/l/ai-tool-drop), a free weekly newsletter that tests one AI tool per issue.

This file is generated. Last updated 2027-01-01. Released under the [MIT License](LICENSE).

## Scheduled publishing

Scheduled Git writes require the repository secret `PUSH_TOKEN`. The workflow checks the account, primary verified email, remote and branch before publishing through the GitHub CLI. A missing or mismatched credential stops publication. Checkout credentials are never reused for pushes.

For a fork, review the repository and owner checks in the workflow and `.github/owner-git.sh` before enabling scheduled writes. Use a token limited to the intended repository with Contents read/write and Email addresses read. Grant issue or pull request permissions only if you use those features.
