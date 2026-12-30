"""Tests for scripts/check_customizations.py"""

import json

import check_customizations as checks
import pytest


def write_skill(folder, header: str, body: str = "Do the thing.\n"):
    path = folder / "my-skill" / "SKILL.md"
    path.parent.mkdir()
    path.write_text(f"---\n{header}\n---\n\n{body}", encoding="utf-8")
    return path


def test_this_repository_has_no_problems(capsys):
    assert checks.main() == 0, capsys.readouterr().out


def test_valid_skill(tmp_path):
    checks.check_skill(write_skill(tmp_path, "name: my-skill\ndescription: Does it."))


@pytest.mark.parametrize(
    ("header", "message"),
    [
        ("name: other\ndescription: Does it.", "must match its folder"),
        ("name: My Skill\ndescription: Does it.", "lowercase"),
        ("name: my-skill", "needs a description"),
        (f"name: my-skill\ndescription: {'x' * 1025}", "longer than 1024"),
        ("name: my-skill\ndescription: Use when: always", "not valid"),
    ],
)
def test_invalid_skill(tmp_path, header, message):
    with pytest.raises(checks.Problem, match=message):
        checks.check_skill(write_skill(tmp_path, header))


def test_skill_without_a_header(tmp_path):
    path = tmp_path / "SKILL.md"
    path.write_text("# My skill\n", encoding="utf-8")
    with pytest.raises(checks.Problem, match="must start with"):
        checks.check_skill(path)


def test_agent_with_an_unknown_tool(tmp_path):
    path = tmp_path / "helper.agent.md"
    path.write_text("---\ndescription: Helps.\ntools: [reed]\n---\n\nHelp.\n")
    with pytest.raises(checks.Problem, match="unknown tool reed"):
        checks.check_agent(path)


def test_instructions_that_match_nothing(tmp_path):
    path = tmp_path / "go.instructions.md"
    path.write_text('---\napplyTo: "**/*.go"\n---\n\nUse gofmt.\n')
    with pytest.raises(checks.Problem, match="matches no files"):
        checks.check_instructions(path)


@pytest.mark.parametrize(
    ("event", "hook", "message"),
    [
        ("beforeTool", {"bash": "true"}, "unknown event"),
        ("preToolUse", {"type": "command"}, "needs a bash"),
        ("preToolUse", {"bash": "python3 missing.py"}, "missing.py not found"),
    ],
)
def test_invalid_hooks(tmp_path, event, hook, message):
    path = tmp_path / "hooks.json"
    path.write_text(json.dumps({"version": 1, "hooks": {event: [hook]}}))
    with pytest.raises(checks.Problem, match=message):
        checks.check_hooks(path)


def test_mcp_server_with_a_secret_in_the_file(tmp_path):
    server = {"type": "http", "url": "https://example.com/mcp"}
    path = tmp_path / ".mcp.json"

    server["headers"] = {"API_KEY": "${API_KEY}"}
    path.write_text(json.dumps({"mcpServers": {"example": server}}))
    checks.check_mcp(path)

    server["headers"] = {"API_KEY": "abc123"}
    path.write_text(json.dumps({"mcpServers": {"example": server}}))
    with pytest.raises(checks.Problem, match="environment variable"):
        checks.check_mcp(path)
