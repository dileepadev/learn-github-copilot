# 7. Customize Copilot

Last checked: 30 December 2026

After this module you can:

- write instructions that Copilot follows in your project
- choose between instructions, a skill and a custom agent
- read the customization files of this repository

## Which one do I need?

| You want | Use | Loaded |
| --- | --- | --- |
| A rule that always applies | Custom instructions | Always |
| A rule for some files | Path-specific instructions | When Copilot works with those files |
| Steps for a task that you repeat | A skill | When the task matches, or when you type its name |
| A role with its own tools and rules | A custom agent | When you choose it |
| A check that must happen every time | A hook | At a fixed moment. See [module 8](08-mcp-and-hooks.md). |
| Data or tools from another system | An MCP server | See [module 8](08-mcp-and-hooks.md) |

Start with instructions. Add the others when you notice that you explain the same thing again and again.

## Instructions

| File | Applies to |
| --- | --- |
| `.github/copilot-instructions.md` | The whole repository |
| `.github/instructions/NAME.instructions.md` | Files that match a pattern |
| `AGENTS.md` | The whole repository. Other AI tools read it too. |

A path-specific file starts with the pattern:

```markdown
---
applyTo: "**/*.py"
---

- Support Python 3.11 and later.
- Write tests with `pytest`.
```

Good instructions are short, and say what Copilot cannot see in the code:

| Weak | Better |
| --- | --- |
| Write clean code. | Use `node:test` for tests. Do not add npm packages. |
| Follow our standards. | Money is stored in cents, as an integer. |
| Always test your work. | Before you finish, run `uv run pytest`. |

Every line is sent with every request, so each one costs credits and attention. Remove a line if Copilot does the right thing without it.

**See it here:** [copilot-instructions.md](../.github/copilot-instructions.md), [AGENTS.md](../AGENTS.md) and [python.instructions.md](../.github/instructions/python.instructions.md)

## Skills

A **skill** is a folder with instructions for one task. It can also contain scripts and templates. Copilot first sees only the name and the description. It reads the rest when the task matches, so a repository can have many skills without filling the context.

```text
.github/skills/
└── generate-tests/
    └── SKILL.md
```

```markdown
---
name: generate-tests
description: Writes tests for existing code in this repository with pytest or the Node.js test runner. Use when asked to add, improve or complete tests.
---

1. Read the code and its documentation.
2. List the cases before writing any test.
```

- `name` has lowercase letters, digits and hyphens, and is the same as the folder name.
- `description` decides whether Copilot finds the skill. Say what it does **and when to use it**.

Type `/generate-tests` in chat to use it directly, or ask for tests and let Copilot choose. Skills for yourself, in all your projects, go in `~/.copilot/skills`.

Skills follow an [open standard](https://agentskills.io), so other AI tools can use them too. Read a skill from someone else before you install it, as you would with a script.

**See it here:** [generate-tests](../.github/skills/generate-tests/SKILL.md) and [add-example](../.github/skills/add-example/SKILL.md)

## Custom agents

A **custom agent** is a role with its own instructions and a limited set of tools:

```markdown
---
name: course-reviewer
description: Reviews a page of this course for wrong or old facts. Does not edit files.
tools: ["read", "search"]
---

You review pages of a course about GitHub Copilot.
```

Save it as `.github/agents/course-reviewer.agent.md`, and choose it in the agents dropdown.

The list of tools is the important part. This agent *cannot* change a file, because it has no tool for it. An instruction such as "do not edit files" is only a request.

**See it here:** [course-reviewer.agent.md](../.github/agents/course-reviewer.agent.md)

## What about prompt files?

Files named `.github/prompts/NAME.prompt.md` are reusable prompts, and you will find them in many projects. In VS Code they run only in the older **Local** harness, which will be removed in February 2027. VS Code recommends skills instead. They do not work in Copilot CLI or on GitHub.

To convert one, move its text to `.github/skills/NAME/SKILL.md`, and add a `name` and a `description`.

## Copilot Memory

On paid plans, Copilot can remember facts about a repository and your own preferences between sessions. Use memory for small things that it notices. Put rules that the team depends on in instructions, where everyone can read and review them.

## Where each file works

| | VS Code | Visual Studio | JetBrains | GitHub website | Copilot CLI |
| --- | --- | --- | --- | --- | --- |
| Instructions | Yes | Yes | Preview | Yes | Yes |
| Skills | Yes | Yes | Preview | Yes | Yes |
| Custom agents | Yes | Yes | Preview | Yes | Yes |
| Prompt files | Yes, until February 2027 | Yes | Preview | No | No |

The [cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) has the full table, with Eclipse and Xcode.

## Common mistakes

- **Two files that disagree.** If `AGENTS.md` and `copilot-instructions.md` say different things, the result is a surprise.
- **Instructions that are out of date.** Copilot believes them. Update them together with the code.
- **A description without "use when".** Copilot then does not know when the skill applies.

Copilot does not report most mistakes in these files. It ignores the file. This repository checks its own with [check_customizations.py](../scripts/check_customizations.py).

## Check yourself

1. A rule applies only to SQL files. Where does it go?
2. Why does a skill cost less context than a long instructions file?
3. An agent must never change files. What do you do?

<details>
<summary>Answers</summary>

1. In a path-specific file, such as `.github/instructions/sql.instructions.md`, with `applyTo: "**/*.sql"`.
2. Copilot loads only the name and description until the task matches.
3. Leave out the tools that edit files and run commands. An instruction alone is not a limit.

</details>

**Practice:** [Exercise 5: Create a skill](../exercises/05-create-a-skill/README.md)

## Read more

- [Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
- [About agent skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)
- [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- [Prompt files in VS Code](https://code.visualstudio.com/docs/agent-customization/prompt-files)

---

Previous: [6. Cloud agent and code review](06-cloud-agent-and-code-review.md) · [Course overview](README.md) · Next: [8. MCP servers and hooks](08-mcp-and-hooks.md)
