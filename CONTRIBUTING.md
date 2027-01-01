# Contributing

## Secrets

| Variable | Purpose |
|----------|---------|
| `GROQ_API_KEY` | Model calls |
| `GITHUB_TOKEN` | Read public issues; provided automatically in Actions |
| `PUSH_TOKEN` | Owner-only fine-grained Actions secret for publishing to this repository with Contents read/write |
| `SLACK_WEBHOOK_AI_PIPELINES` | Optional digest after a manual publication |

## Pipeline rules

1. Only **open** issues with 20+ positive reactions and 12 months without activity qualify. The live status is checked again right before the analysis.
2. The model sees only numbered sources. An analysis needs at least two distinct quotations matched after text normalization.
3. Technologies and version numbers that appear in no source cause a rejection.
4. The demand score comes from `scripts/scoring.py`, never from the model.
5. A PoC is published only after a syntax or compile check. It is never executed.
6. Every weekly run refreshes the upstream status of all published analyses.
7. The lab does not comment on other projects' issues.

## Layout

| Script | Role |
|--------|------|
| `scanner.py` | Finds candidates and stores them in `graveyard/` |
| `upstream.py` | Live issue status |
| `grounding.py` | Collects sources, checks quotes and names |
| `analyzer.py` | Picks a candidate and drives the model |
| `poc_validator.py` | Syntax and compile gate |
| `generator.py` | Writes `resurrections/<slug>/` |
| `archive_audit.py` | Refreshes status and banners |
| `stats.py`, `readme_generator.py`, `site_generator.py` | Publish the results |

`README.md` is generated. Edit the template in `scripts/readme_generator.py`.

## Checks

```bash
pip install -r requirements.txt
npm install --global typescript@5.9.3
pytest -q
ruff check scripts tests
```

## Offline replay

Use Python 3.12. After installing requirements, run `python scripts/demo.py` from the repository root and open `_demo/index.html`. The replay uses fixed GitHub and Groq responses in a temporary workspace. It exercises candidate selection, quotation checks, scoring, report writing and the static build. Its fictional source links do not resolve. To browse real reports locally run `python scripts/site_generator.py --out _site`.

## Weekly operation

The schedule only refreshes upstream statuses. A new analysis starts with a manual dispatch or a local `python scripts/runner.py`. Quote and wording checks can pass a wrong conclusion, so read the draft against the whole thread and the release notes before merging it.

Manual dispatch defaults to a preview. This still reads GitHub and uses Groq quota unless archive-only is selected. It never pushes in preview mode. Scheduled runs require the owner's token and main. The generation job uses read-only repository permissions. Only its validated data patch is transferred to a fresh publishing job. Owner pushes trigger CI and Pages through the push event.

A dispatch with preview off publishes without that reading, so prefer a local run on a branch.

If the gate reports paused, check the repository secret, account and branch. Never copy a CLI session credential into Actions. If analysis fails, the job reports failure and may still publish an independently completed archive refresh. Verify the run summary and last checked date. The correction form accepts supporting evidence for outdated or inaccurate claims.

For a new evidence schema, set `evidence_level` explicitly. Legacy v2 reports retain verified status. Refresh failures preserve the previous check date. A syntax check does not imply type safety, successful execution or feature correctness.
