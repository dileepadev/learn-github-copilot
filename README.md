# Learn GitHub Copilot

A free, practical course about [GitHub Copilot](https://github.com/features/copilot), for developers who are new to it or who only use it to complete code. It covers inline suggestions, chat, agents, the command line, code review and customization, and how to check what Copilot gives you.

**[Start with module 1](docs/01-what-copilot-is.md)** · [Course overview](docs/README.md) · [Exercises](exercises/README.md) · [Glossary](docs/glossary.md)

## What is here

| Part | Content |
| --- | --- |
| [Course](docs/README.md) | Ten short modules, from the first suggestion to working safely with agents |
| [Exercises](exercises/README.md) | Five exercises, each with a check that tells you when you are done |
| [Examples](examples/) | Python and JavaScript functions that Copilot helped to write, with notes about the bugs a review found |
| [Copilot files](.github/) | Working instructions, skills, a custom agent, a hook and an MCP server to learn from |

## The course

1. [What GitHub Copilot is](docs/01-what-copilot-is.md)
2. [Set up and inline suggestions](docs/02-inline-suggestions.md)
3. [Chat, and prompts that work](docs/03-chat-and-prompts.md)
4. [Plan mode and agent mode](docs/04-plan-and-agent-mode.md)
5. [Copilot CLI](docs/05-copilot-cli.md)
6. [Cloud agent and code review on GitHub](docs/06-cloud-agent-and-code-review.md)
7. [Customize Copilot](docs/07-customize.md)
8. [MCP servers and hooks](docs/08-mcp-and-hooks.md)
9. [Models, cost, and Microsoft Foundry](docs/09-models-cost-and-foundry.md)
10. [Review AI-written code and work safely](docs/10-review-and-safety.md)

## Quick start

To read the course, you need nothing but a browser. For the exercises you need a GitHub account with Copilot, an editor, Git, and [uv](https://docs.astral.sh/uv/getting-started/installation/).

1. [Fork this repository](https://github.com/dileepadev/learn-github-copilot/fork) and clone your fork.
2. Install the tools and run the tests:

   ```bash
   uv sync
   uv run pytest
   ```

3. Open the folder in your editor and start with [Exercise 1](exercises/01-inline-suggestions/README.md).

This repository contains [a hook](.github/hooks/guard.py) that runs on your computer when you use Copilot here. It blocks a few git commands that lose work. [Module 8](docs/08-mcp-and-hooks.md#hooks) explains it. Read it before you trust the folder.

## What it costs

The course is free. [Copilot Free](https://docs.github.com/en/copilot/get-started/plans) is enough to start. Code review on GitHub, choosing a model, and a larger monthly allowance need a paid plan. The checks in this repository never call Copilot.

## How current is it?

Copilot changes every month. Each page shows when it was last checked against the official documentation, and links to its sources. If something is wrong, please [open an issue](https://github.com/dileepadev/learn-github-copilot/issues/new/choose).

This is a community project. It is not an official GitHub or Microsoft course.

## Contributing

Corrections are very welcome, also small ones. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE)
