"""Tests for the Copilot hook in .github/hooks/guard.py"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

HOOKS = Path(__file__).resolve().parent.parent / ".github" / "hooks"


def run_guard(payload: str) -> subprocess.CompletedProcess:
    """Run the hook the way Copilot does, as a separate program."""
    command = [sys.executable, str(HOOKS / "guard.py")]
    return subprocess.run(command, input=payload, capture_output=True, text=True)


def decision(command: str) -> str:
    result = run_guard(
        json.dumps({"toolName": "bash", "toolArgs": {"command": command}})
    )
    assert result.returncode == 0, result.stderr
    if not result.stdout:
        return "no opinion"
    output = json.loads(result.stdout)
    assert output["permissionDecisionReason"]
    return output["permissionDecision"]


@pytest.mark.parametrize(
    "command",
    [
        "git push --force",
        "git push -f origin docs/readme",
        "git push -uf origin docs/readme",
        "git push origin +docs/readme",
        "git push origin main",
        "git push origin HEAD:main",
        "git push origin HEAD:refs/heads/main",
        "git -C ../other push --force",
        "git add . && git commit -m 'x' && git push -f",
        "git status; git push --force",
        "git status\ngit reset --hard HEAD~1",
        "(git reset --hard)",
        "git clean -xfd",
        "git clean --force",
    ],
)
def test_blocks(command):
    assert decision(command) == "deny"


@pytest.mark.parametrize(
    "command",
    [
        "",
        "ls -la",
        "git status",
        "git",
        "git push -u origin docs/readme",
        "git push --force-with-lease origin docs/readme",
        "git push origin docs/main-page",
        "git reset HEAD~1",
        "git clean -nfd",
        "git commit -m 'Explain git push --force'",
        "rm -f main && git push origin docs/readme",
        "cat <<'END'\nDon't worry\nEND",
    ],
)
def test_has_no_opinion_about_other_commands(command):
    assert decision(command) == "no opinion"


def test_accepts_arguments_as_a_json_string():
    arguments = json.dumps({"command": "git push --force"})
    result = run_guard(json.dumps({"toolName": "bash", "toolArgs": arguments}))
    assert json.loads(result.stdout)["permissionDecision"] == "deny"


def test_fails_on_input_it_does_not_understand():
    # Copilot blocks the command when a preToolUse hook fails, which is the safe side.
    assert run_guard("not json").returncode != 0
