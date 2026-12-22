# Contributing

## Secrets

| Variable | Purpose |
|----------|---------|
| `GROQ_API_KEY` | Model calls |
| `GITHUB_TOKEN` | Read public issues; provided automatically in Actions |
| `SLACK_WEBHOOK_AI_PIPELINES` | Optional weekly digest |

## Pipeline rules

1. Only **open** issues with 20+ reactions and 12 months without activity qualify. The live status is checked again right before the analysis.
2. The model sees only numbered sources. An analysis needs at least two quotes that match their source word for word.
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
npm install --global typescript@5
pytest -q
ruff check scripts tests
```
