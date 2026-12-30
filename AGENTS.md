# Agent instructions

Instructions for AI coding agents that work in this repository, such as GitHub Copilot.

## What this repository is

A course about GitHub Copilot. The readers are developers who are new to it.

| Path | Content |
| --- | --- |
| `examples/` | Small functions in Python and JavaScript that Copilot helped to write, with tests |
| `docs/` | The course: ten modules, a glossary, and a page about what changed |
| `exercises/` | Five exercises, each with a check |
| `exercises/solutions/` | One solution for each exercise |
| `scripts/` | The checks for links, exercises and Copilot customization files |
| `tests/` | Tests for the scripts and the Copilot hook |
| `.github/` | Copilot customization files, templates and workflows |

## Commands

Set up once, with [uv](https://docs.astral.sh/uv/) and Node.js 22 or later:

```bash
uv sync
```

Run these before you say that a change is finished. All of them must succeed:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
node --test examples/javascript/tests/*.test.js
uv run python scripts/check_links.py
uv run python scripts/check_customizations.py
uv run python scripts/check_exercises.py
npx --yes markdownlint-cli2
```

## Rules

- **Exercises are unfinished on purpose.** Do not complete or fix files in `exercises/` unless the user is working on that exercise and asks you to. In `exercises/03-find-the-bugs/orders.py` the bugs are the exercise.
- **Do not spoil solutions.** Do not read, quote or copy from `exercises/solutions/` unless the user asks for the solution.
- Do not change, skip or delete a test to make it pass.
- Do not add a dependency for something the standard library can do. If one is needed, explain why.
- Work on a branch. Never push to `main`, and never force push.
- Follow `COMMIT_MESSAGE_GUIDELINES.md` and `BRANCH_NAMING_GUIDELINES.md`.
