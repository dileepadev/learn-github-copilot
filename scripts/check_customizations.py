#!/usr/bin/env python3
"""Check this repository's Copilot customization files.

    uv run python scripts/check_customizations.py

This finds mistakes that Copilot does not report: it silently ignores a skill with a
wrong name, or instructions whose pattern matches nothing. It does not call Copilot,
so it cannot tell you whether an instruction works well.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

# From the custom agents and hooks references in GitHub Docs, checked 30 December 2026.
TOOL_ALIASES = {
    "*", "execute", "shell", "bash", "powershell", "read", "notebookread", "edit",
    "multiedit", "write", "notebookedit", "search", "grep", "glob", "agent",
    "custom-agent", "task", "web", "websearch", "webfetch", "todo", "todowrite",
}  # fmt: skip
HOOK_EVENTS = {
    "sessionStart", "sessionEnd", "userPromptSubmitted", "userPromptTransformed",
    "preToolUse", "postToolUse", "postToolUseFailure", "permissionRequest",
    "agentStop", "subagentStart", "subagentStop", "preCompact", "errorOccurred",
    "notification",
}  # fmt: skip
MAX_AGENT_PROMPT = 30_000
SKILL_NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


class Problem(Exception):
    """Something in a customization file that needs fixing."""


def require(condition: object, message: str) -> None:
    if not condition:
        raise Problem(message)


def frontmatter(path: Path) -> tuple[dict, str]:
    """Split a Markdown file into its YAML header and its body."""
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.DOTALL)
    if not match:
        raise Problem("must start with a YAML header between two --- lines")
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as error:
        raise Problem(f"the YAML header is not valid: {error}") from error
    require(isinstance(data, dict), "the YAML header must have name: value lines")
    require(match.group(2).strip(), "has no text after the YAML header")
    return data, match.group(2)


def text_field(data: dict, name: str, limit: int) -> str:
    value = data.get(name)
    require(isinstance(value, str) and value.strip(), f"needs a {name}")
    require(len(value) <= limit, f"{name} is longer than {limit} characters")
    return value


def check_skill(path: Path) -> None:
    data, _ = frontmatter(path)
    name = text_field(data, "name", 64)
    require(
        SKILL_NAME.fullmatch(name),
        "name can only have lowercase letters, digits and single hyphens",
    )
    require(name == path.parent.name, f"name must match its folder, {path.parent.name}")
    text_field(data, "description", 1024)


def check_agent(path: Path) -> None:
    data, body = frontmatter(path)
    text_field(data, "description", 1024)
    require(
        len(body) <= MAX_AGENT_PROMPT,
        f"the prompt is longer than {MAX_AGENT_PROMPT} characters",
    )
    tools = data.get("tools", ["*"])
    require(isinstance(tools, list), "tools must be a list")
    servers = set(mcp_servers(ROOT / ".mcp.json")) | {"github", "playwright"}
    for tool in tools:
        server, slash, _ = str(tool).partition("/")
        if slash:
            require(server in servers, f"tool {tool} names an unknown MCP server")
        else:
            require(str(tool).lower() in TOOL_ALIASES, f"unknown tool {tool}")


def check_instructions(path: Path) -> None:
    data, _ = frontmatter(path)
    for pattern in text_field(data, "applyTo", 1024).split(","):
        pattern = pattern.strip()
        require(any(ROOT.glob(pattern)), f"applyTo {pattern} matches no files")


def load_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise Problem(f"is not valid JSON: {error}") from error
    require(isinstance(data, dict), "must be a JSON object")
    return data


def check_hooks(path: Path) -> None:
    data = load_json(path)
    require(data.get("version") == 1, 'needs "version": 1')
    require(data.get("hooks"), "has no hooks")
    for event, hooks in data["hooks"].items():
        require(event in HOOK_EVENTS, f"unknown event {event}")
        for hook in hooks:
            keys = ("bash", "powershell", "command")
            commands = [hook[key] for key in keys if key in hook]
            require(commands, f"{event}: needs a bash, powershell or command value")
            for script in re.findall(r"\S+\.(?:py|sh|ps1|js)\b", " ".join(commands)):
                folder = ROOT / hook.get("cwd", ".")
                require((folder / script).is_file(), f"{event}: {script} not found")


def mcp_servers(path: Path) -> dict:
    return load_json(path).get("mcpServers", {}) if path.exists() else {}


def check_mcp(path: Path) -> None:
    servers = mcp_servers(path)
    require(servers, "needs at least one server under mcpServers")
    for name, server in servers.items():
        if server.get("type") in ("http", "sse"):
            url = server.get("url", "")
            require(url.startswith("https://"), f"{name}: url must start with https://")
        else:
            require(server.get("command"), f"{name}: needs a command or a type and url")
        for field in ("headers", "env"):
            for key, value in server.get(field, {}).items():
                secret = re.search(r"key|token|secret|password|auth", key, re.I)
                require(
                    not secret or "$" in value,
                    f"{name}: use an environment variable for {key}, like ${{{key}}}",
                )


def check_paths(path: Path) -> None:
    """Check that the files and folders named in general instructions exist."""
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.DOTALL)
    for name in re.findall(r"`([\w.\-/]+(?:/|\.(?:md|py|js|json|toml|yml)))`", text):
        require((ROOT / name).exists(), f"mentions {name}, which does not exist")


CHECKS = [
    ("AGENTS.md", check_paths),
    (".github/copilot-instructions.md", check_paths),
    (".github/instructions/**/*.instructions.md", check_instructions),
    (".github/skills/*/SKILL.md", check_skill),
    (".github/agents/*.agent.md", check_agent),
    (".github/hooks/*.json", check_hooks),
    (".mcp.json", check_mcp),
]


def main() -> int:
    problems = []
    checked = 0
    for pattern, check in CHECKS:
        paths = sorted(ROOT.glob(pattern))
        if not paths:
            problems.append(f"{pattern}: no such file")
        for path in paths:
            checked += 1
            try:
                check(path)
            except Problem as problem:
                problems.append(f"{path.relative_to(ROOT).as_posix()}: {problem}")
    for problem in problems:
        print(problem)
    print(f"{checked} customization files, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
