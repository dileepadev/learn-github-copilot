# 1. What GitHub Copilot is

Last checked: 30 December 2026

After this module you can:

- explain what Copilot does, in four groups
- choose where to use it
- choose a plan

## An assistant that writes, explains and does

GitHub Copilot is an AI assistant for software work. It sends your question, and the code around it, to a **large language model**: a program that has learned patterns from a very large amount of text and code. The model predicts a useful answer. It does not look the answer up, so it can be wrong and still sound sure.

GitHub sorts what Copilot does into four groups:

| Group | What happens | Example |
| --- | --- | --- |
| Assistive | Copilot reacts while you work | It suggests the next line, or explains an error |
| Agentic | You describe a goal, and Copilot works through the steps | It changes six files, runs the tests, and fixes what failed |
| Customization | You teach Copilot how your project works | A file that says which test command to run |
| External agents, models and tools | Other systems work with Copilot | A server that lets it search your documentation |

An **agent** is an AI model that can use tools, such as reading files or running commands, and that repeats "act, look at the result, decide" until the task is done.

In all four groups you stay responsible for the code. Copilot proposes, and you review.

## Where you can use it

| Place | Good for | Module |
| --- | --- | --- |
| Your editor: VS Code, Visual Studio, JetBrains IDEs, Eclipse, Xcode | Writing and changing code yourself, with help | [2](02-inline-suggestions.md), [3](03-chat-and-prompts.md), [4](04-plan-and-agent-mode.md) |
| Copilot CLI | Working in the terminal, and scripts | [5](05-copilot-cli.md) |
| GitHub website | Handing over an issue, and pull request reviews | [6](06-cloud-agent-and-code-review.md) |
| GitHub Copilot app (desktop) | Several agent tasks at the same time, across repositories | |
| GitHub Mobile and GitHub Desktop | Quick questions, and commit messages | |
| Copilot SDK | Building your own tools on top of Copilot | |

You do not need all of them. This course uses VS Code for most steps, because it has the most features. The ideas are the same in other editors, but some buttons have different names. The [feature matrix](https://docs.github.com/en/copilot/reference/copilot-feature-matrix) shows what each editor supports.

## Plans

| Plan | Price per month | AI credits per month | Good to know |
| --- | --- | --- | --- |
| Free | $0 | A small allowance | 2,000 inline suggestions a month. Copilot chooses the model. No code review on GitHub. |
| Student | $0 | An allowance | For verified students. Copilot chooses the model. |
| Pro | $10 | 1,500 | You can choose the model. Free for some teachers and open source maintainers. |
| Pro+ | $39 | 7,000 | More models |
| Max | $100 | 20,000 | For heavy use |
| Business | $19 per person | 1,900 per person | For organizations, with policies and central billing |
| Enterprise | $39 per person | 3,900 per person | For enterprises on GitHub Enterprise Cloud |

An **AI credit** is the unit that Copilot uses to measure work, and it is worth $0.01. Chat and agents use credits. Inline suggestions do not. [Module 9](09-models-cost-and-foundry.md) explains how to keep the cost low.

**Start with Free.** It includes inline suggestions, chat, agent mode, the CLI and the app, and it is enough to start this course. If you get Copilot from your company, use that account, and ask which features are turned on.

## Common mistakes

- **Trusting an answer because it sounds sure.** The tone says nothing about whether it is right.
- **Paying before trying.** Use up the Free allowance first. You will then know which part you need more of.
- **Reading old articles.** Copilot changes every month. See [What changed](whats-changed.md) for names that you may still find.

## Check yourself

1. What is the difference between an assistive and an agentic feature?
2. Do inline suggestions use AI credits?
3. Why can Copilot give a wrong answer without a warning?

<details>
<summary>Answers</summary>

1. An assistive feature reacts to what you are doing, and you apply each result yourself. An agentic feature gets a goal and works through several steps, including running tools.
2. No. The Free plan limits how many you get each month, but they are not billed in credits.
3. The model predicts text that fits. It does not check whether the text is true.

</details>

## Read more

- [About GitHub Copilot](https://docs.github.com/en/copilot/get-started/about-github-copilot)
- [Where to use GitHub Copilot](https://docs.github.com/en/copilot/get-started/where-to-use-github-copilot)
- [Plans for GitHub Copilot](https://docs.github.com/en/copilot/get-started/plans)

---

[Course overview](README.md) · Next: [2. Set up and inline suggestions](02-inline-suggestions.md)
