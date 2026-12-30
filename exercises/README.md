# Exercises

Five short exercises. Each one practices a different way to work with Copilot, and each has a check that you can run, so you know when you are done.

| Exercise | You practice | Module | Time |
| --- | --- | --- | --- |
| [1. Inline suggestions](01-inline-suggestions/README.md) | Writing a comment that gets the right code | [2](../docs/02-inline-suggestions.md) | 15 min |
| [2. Write tests](02-write-tests/README.md) | Getting tests that really find bugs | [3](../docs/03-chat-and-prompts.md) | 20 min |
| [3. Find the bugs](03-find-the-bugs/README.md) | Reviewing code with Copilot, and checking its answer | [3](../docs/03-chat-and-prompts.md), [10](../docs/10-review-and-safety.md) | 20 min |
| [4. Give an agent a task](04-agent-task/README.md) | Planning, delegating and reviewing a change | [4](../docs/04-plan-and-agent-mode.md) | 30 min |
| [5. Create a skill](05-create-a-skill/README.md) | Teaching Copilot a task you repeat | [7](../docs/07-customize.md) | 20 min |

## Before you start

1. Fork this repository, clone your fork, and open the folder in your editor.
2. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), which also installs Python for you if needed.
3. Install the tools from the root of the repository:

   ```bash
   uv sync
   ```

4. Create a branch, so that you can look back at every change:

   ```bash
   git switch -c my-exercises
   ```

You need Copilot for the exercises. The Free plan is enough to start, but its monthly allowance is small, so use a new chat for each exercise. The checks themselves never call Copilot.

## Solutions

There is one solution for each exercise in [solutions/](solutions/). Yours can look different and still be right. The instructions for this repository ask Copilot not to read that folder unless you ask for a solution. That is a request, not a lock, so check that Copilot did not copy from it.

To start an exercise again, restore its files. This deletes your changes in that folder:

```bash
git restore exercises/01-inline-suggestions
```
