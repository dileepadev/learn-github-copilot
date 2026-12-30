# 5. Copilot CLI

Last checked: 30 December 2026

After this module you can:

- use Copilot in the terminal
- control what it may do there
- call it from a script

## Install and start

Choose one:

```bash
npm install -g @github/copilot
```

```bash
winget install GitHub.Copilot
```

```bash
brew install --cask copilot-cli
```

The first one needs Node.js 22 or later. The second is for Windows, and the third for macOS and Linux.

Go to a project folder and start it:

```bash
copilot
```

Copilot asks whether you trust the files in the folder. Say yes only for code that you know, because files in a project can contain instructions and hooks for Copilot. Then type `/login` if you are not signed in.

Copilot CLI is an agent. It can read and change files, run commands, and work with your issues and pull requests on GitHub. All plans include it.

## Useful commands

| Type | To |
| --- | --- |
| `@README.md` | Add a file as context |
| `/model` | Choose a model |
| `/context` | See how full the context window is |
| `/compact` | Summarize the conversation to make room |
| `/new` | Start again with an empty conversation |
| `/undo` | Go back to an earlier message, with or without its file changes |
| `/review` | Review your changes |
| `/skills list` | See the skills it found |
| `/help` | See everything else |

The **context window** is the amount of text that a model can use at one time. Copilot CLI summarizes the conversation by itself when the window is almost full, and details can get lost. Start a new conversation for a new task.

## Control what it may do

Copilot CLI reads and searches files without asking. It asks before it runs commands that change something, edits files, or opens web addresses. You can decide some of this when you start it:

```bash
copilot --allow-tool='shell(git:*)' --deny-tool='shell(git push)'
```

This allows every `git` command except `git push`.

| Option | Effect |
| --- | --- |
| `--allow-tool='write'` | Edit files without asking |
| `--allow-tool='shell(npm test)'` | Run this one command without asking |
| `--deny-tool='shell(rm)'` | Never run `rm` |
| `--available-tools='view,grep,glob'` | Offer only these tools to the model |

**Deny always wins**, also over permissions that you saved earlier. To take back what you allowed, type `/reset-allowed-tools`.

If you are asked too often, type `/permissions assisted`. A model then checks each request, approves the ones it judges to be safe, and asks you about the others.

> [!WARNING]
> `--allow-all`, also called `--yolo`, turns off every question. Use it only where nothing can break, such as in a container without your keys and files. Never make it a default.

## Use it in a script

With `-p`, Copilot answers one prompt and stops:

```bash
copilot -p 'Explain the last commit in two sentences' -s --allow-tool='shell(git:*)'
```

`-s` prints only the answer. In an automated run, add `--no-ask-user`, because nobody is there to answer a question.

In a workflow, Copilot needs a token. Create a fine-grained personal access token with the **Copilot Requests** permission, save it as a secret, and pass it in the environment variable `COPILOT_GITHUB_TOKEN`.

The answer can be different each time. Use it for text that a person will read, such as a summary. Do not let it decide on its own whether to publish something.

## Common mistakes

- **Starting it in your home folder.** Start it in the project, so that it cannot reach more than it needs.
- **Allowing `shell`.** That allows every command. Name the command that you mean.
- **Choosing "don't ask again" without reading.** The choice is saved for this repository.

## Check yourself

1. You allow `shell(git:*)` and deny `shell(git push)`. Can Copilot push?
2. What does `-p` do?
3. Where is `--allow-all` acceptable?

<details>
<summary>Answers</summary>

1. No. A deny rule always wins.
2. It runs one prompt without an interactive session, which is useful in scripts.
3. In an isolated environment, such as a container, where a wrong command cannot damage anything that matters.

</details>

## Read more

- [Getting started with GitHub Copilot CLI](https://docs.github.com/en/copilot/get-started/cli-quickstart)
- [Allowing and denying tool use](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools)
- [Running GitHub Copilot CLI programmatically](https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/run-cli-programmatically)

---

Previous: [4. Plan mode and agent mode](04-plan-and-agent-mode.md) · [Course overview](README.md) · Next: [6. Cloud agent and code review](06-cloud-agent-and-code-review.md)
