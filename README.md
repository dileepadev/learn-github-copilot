# Learn GitHub Copilot

This project is designed to explore and demonstrate the capabilities of GitHub Copilot. It includes examples, exercises, and demonstrations to help developers get the most out of AI-powered coding assistance.

## What is GitHub Copilot?

[GitHub Copilot](https://github.com/features/copilot) is an AI-powered coding assistant developed by GitHub and OpenAI. It helps developers write code faster by providing intelligent code completions, suggestions, and entire function implementations directly in the editor.

## Key Capabilities

- **Code Completion** – Suggests single lines or entire functions as you type
- **Code Generation** – Generates boilerplate, data structures, and algorithms from comments
- **Documentation** – Writes docstrings and inline comments automatically
- **Test Generation** – Creates unit tests for existing functions
- **Language Support** – Works across dozens of languages including Python, JavaScript, TypeScript, Go, Java, C#, and more

## Getting Started

1. **Install GitHub Copilot** – Available as an extension for [VS Code](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot), JetBrains IDEs, Neovim, and more.
2. **Authenticate** – Sign in with your GitHub account that has an active Copilot subscription.
3. **Start coding** – Open any file and start typing; Copilot will suggest completions automatically.
4. **Accept suggestions** – Press `Tab` to accept a suggestion, or `Esc` to dismiss it.

## Examples

The `examples/` directory contains hands-on demonstrations of GitHub Copilot capabilities:

| Example | Description |
| --------- | ------------- |
| [`examples/python/basics.py`](examples/python/basics.py) | Python functions generated with Copilot assistance |
| [`examples/python/tests/test_basics.py`](examples/python/tests/test_basics.py) | pytest tests for the Python examples |
| [`examples/javascript/basics.js`](examples/javascript/basics.js) | JavaScript utilities generated with Copilot assistance |
| [`examples/javascript/tests/basics.test.js`](examples/javascript/tests/basics.test.js) | Node.js tests for the JavaScript examples |

The `exercises/` directory has [five exercises](exercises/README.md), each with a check that you can run.

## GitHub Copilot Configuration Files

This repository includes dedicated GitHub Copilot configuration files to enhance Copilot's suggestions and enable reusable workflows:

| File | Purpose |
| ------ | --------- |
| [`.github/copilot-instructions.md`](.github/copilot-instructions.md) | Repository-wide custom instructions applied to every Copilot interaction |
| [`.github/instructions/python.instructions.md`](.github/instructions/python.instructions.md) | Path-specific instructions applied when working on Python files |
| [`.github/instructions/javascript.instructions.md`](.github/instructions/javascript.instructions.md) | Path-specific instructions applied when working on JavaScript files |
| [`.github/skills/`](.github/skills/) | Skills for adding an example and for writing tests |
| [`.github/agents/course-reviewer.agent.md`](.github/agents/course-reviewer.agent.md) | Custom agent that reviews course pages |
| [`.github/hooks/guard.json`](.github/hooks/guard.json) | Hook that stops a few git commands that lose work |
| [`.mcp.json`](.mcp.json) | Connects Copilot to the Microsoft Learn documentation |
| [`AGENTS.md`](AGENTS.md) | Instructions for AI coding agents (Copilot agent mode, etc.) |

## Contributing

Contributions and improvements are encouraged to enhance the quality and usefulness of this repository. Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on how to get involved.

## License

This repository does not currently include an explicit open-source license. All rights are reserved. You may browse and learn from the code in this repository, but you may not copy, distribute, or reuse it in your own projects without explicit permission from the project owner or until a LICENSE file is added.
