"""Exercise the actual Actions shell snippets with no git writes or network."""
import os
from pathlib import Path
import shutil
import subprocess
import textwrap

import pytest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / ".github/workflows/daily-resurrection.yml").read_text(encoding="utf-8")
BASH = "C:/Program Files/Git/bin/bash.exe" if os.name == "nt" else shutil.which("bash")
pytestmark = pytest.mark.skipif(not BASH or not Path(BASH).exists(), reason="requires Bash")


def snippet(step):
    block = WORKFLOW.split(step, 1)[1].split("run: |", 1)[1].split("\n      - ", 1)[0].split("\n\n  ", 1)[0]
    return textwrap.dedent(block).strip()


def execute(tmp_path, script, **values):
    return subprocess.run(
        [BASH, "-ec", script], cwd=tmp_path, capture_output=True, text=True, timeout=15,
        env={**os.environ, "GITHUB_STEP_SUMMARY": "summary", "GITHUB_OUTPUT": "out", "RUNNER_TEMP": ".", **values},
    )


@pytest.mark.parametrize("token,owner,ok", [("", "", False), ("test", "bot", False), ("test", "mohabdelkarim", True)])
def test_gate(tmp_path, token, owner, ok):
    script = 'gh() { echo "$MOCK_USER"; }\n' + snippet("Require owner credentials")
    result = execute(tmp_path, script, GITHUB_REF="refs/heads/main", GITHUB_REPOSITORY_OWNER="mohabdelkarim",
                     TOKEN=token, MOCK_USER=owner)
    assert (result.returncode == 0) == ok, result.stderr
    if not token:
        assert "Paused" in (tmp_path / "summary").read_text()


@pytest.mark.parametrize("analysis,reported,outcome", [
    ("skipped", "", "refreshed"), ("success", "refreshed", "refreshed"),
    ("success", "analysed", "analysed"), ("success", "rejected", "rejected"),
    ("success", "no_candidate", "no_candidate"),
    ("failure", "provider_unavailable", "provider_unavailable"), ("failure", "", "failed"),
])
def test_package_outcome(tmp_path, analysis, reported, outcome):
    script = 'git() { echo "$*" >> commands; return 0; }\npython() { return 0; }\n' + snippet("- id: package")
    result = execute(tmp_path, script, ANALYSIS=analysis, REPORTED=reported, PREVIEW="true")
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "out").read_text().strip() == f"outcome={outcome}"
    assert (tmp_path / "commands").read_text().splitlines() == [
        "add -- resurrections graveyard stats README.md", "diff --cached --quiet"
    ]


def test_preview_and_credentials_are_isolated():
    generate = WORKFLOW.split("  generate:", 1)[1].split("  publish:", 1)[0]
    assert "PUSH_TOKEN" not in generate and "persist-credentials: false" in generate
    assert "!inputs.dry_run && needs.generate.outputs.changed" in WORKFLOW
    assert "workflow_run:" not in (Path(__file__).resolve().parents[1] / ".github/workflows/pages.yml").read_text()


@pytest.mark.parametrize("account,email,allowed", [
    ("mohabdelkarim", "owner@example.test", True), ("other", "owner@example.test", False),
    ("mohabdelkarim", "", False),
])
def test_publish_identity_guard(tmp_path, account, email, allowed):
    (tmp_path / ".github").mkdir()
    shutil.copy(ROOT / ".github/owner-git.sh", tmp_path / ".github/owner-git.sh")
    url = "https://github.com/mohabdelkarim/ai-idea-resurrection-lab"
    mocks = (
        'gh() { case "$*" in "api user --jq .login") echo "$ACCOUNT";; *) echo "$EMAIL";; esac; }\n'
        'git() { case "$1" in branch) echo main;; remote) echo "' + url + '";; '
        'var) echo "MOHAbdelkarim <$EMAIL> 0 +0000";; diff) return 1;; config) ;; *) echo "$*" >> commands;; esac; }\n'
    )
    result = execute(tmp_path, mocks + snippet("Publish as repository owner"), ACCOUNT=account, EMAIL=email,
                     RESULT="analysed", GH_TOKEN="test", GITHUB_REF="refs/heads/main",
                     GITHUB_REPOSITORY="mohabdelkarim/ai-idea-resurrection-lab")
    assert (result.returncode == 0) == allowed, result.stderr
    if allowed:
        assert (tmp_path / "commands").read_text().splitlines()[-2:] == [
            "pull --rebase origin main", "push origin HEAD:main"]
    else:
        assert not (tmp_path / "commands").exists()


def test_the_schedule_never_publishes_an_unreviewed_case():
    step = WORKFLOW.split("id: analyse", 1)[1].split("env:", 1)[0]
    assert "github.event_name == 'workflow_dispatch'" in step
