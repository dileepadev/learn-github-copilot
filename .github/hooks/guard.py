"""Stop Copilot from running a few git commands that lose work.

Copilot runs this before every shell command and sends the details as JSON on
standard input. Printing a "deny" decision stops the command and tells Copilot why.
Printing nothing leaves the normal permission rules in charge.

This is a safety net for honest mistakes, not a security boundary: a script, an alias
or a variable can hide a command from it. If this script crashes, Copilot blocks the
command.
"""

import json
import re
import shlex
import sys

# Options of git itself that take a value, as in: git -C folder push
GIT_OPTIONS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}


def split_commands(line: str) -> list[list[str]]:
    """Split a shell line into commands, each a list of words."""
    commands = []
    for part in line.splitlines():
        lexer = shlex.shlex(part, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        try:
            words = list(lexer)
        except ValueError:  # Unclosed quotes, for example in the text of a heredoc.
            words = part.split()
        command: list[str] = []
        for word in words:
            if re.fullmatch(r"[();<>|&]+", word):
                commands.append(command)
                command = []
            else:
                command.append(word)
        commands.append(command)
    return [command for command in commands if command]


def has_flag(words: list[str], short: str, long: str) -> bool:
    """Check for -f, for -f inside a group such as -xfd, and for --force."""
    return any(
        word == long or re.fullmatch(rf"-[a-zA-Z]*{short}[a-zA-Z]*", word)
        for word in words
    )


def problem_with(command: list[str]) -> str | None:
    """Return why a command is not allowed, or None if it is fine."""
    if "git" not in command:
        return None
    words = command[command.index("git") + 1 :]
    while words and words[0].startswith("-"):
        words = words[2:] if words[0] in GIT_OPTIONS_WITH_VALUE else words[1:]
    if not words:
        return None

    action, rest = words[0], words[1:]
    if action == "push":
        if has_flag(rest, "f", "--force") or any(word.startswith("+") for word in rest):
            return "A force push can delete other people's commits."
        if any(word.split(":")[-1] in ("main", "refs/heads/main") for word in rest):
            return "Changes to main go through a pull request. Push a branch instead."
    if action == "reset" and "--hard" in rest:
        return "git reset --hard deletes uncommitted work. Use git stash instead."
    if (
        action == "clean"
        and has_flag(rest, "f", "--force")
        and not has_flag(rest, "n", "--dry-run")
    ):
        return "git clean deletes untracked files for good. List them with -n first."
    return None


def main() -> None:
    event = json.load(sys.stdin)
    arguments = event.get("toolArgs") or {}
    if isinstance(arguments, str):
        arguments = json.loads(arguments)
    for command in split_commands(arguments.get("command", "")):
        if reason := problem_with(command):
            decision = {
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
            print(json.dumps(decision))
            return


if __name__ == "__main__":
    main()
