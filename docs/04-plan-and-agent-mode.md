# 4. Plan mode and agent mode

Last checked: 30 December 2026

After this module you can:

- choose between Ask, Plan and Agent
- let an agent change several files, and stay in control
- review what it did

## Three ways to work

Choose the mode in the dropdown at the bottom of Copilot Chat:

| Mode | Changes files? | Use it when |
| --- | --- | --- |
| **Ask** | No | You want to understand something |
| **Plan** | No, not until you approve the plan | The task is large, or you are not sure how to do it |
| **Agent** | Yes | You know what you want, and can check the result |

Agent mode works in VS Code, Visual Studio, JetBrains IDEs, Eclipse and Xcode. Plan mode works in all of them except Visual Studio, and it is still in preview in some editors.

If **Agent** is missing from the list, your organization may have turned it off.

## Plan first

1. Choose **Plan** and describe the task.
2. Copilot reads your code without changing it, and answers with steps and open questions.
3. Answer the questions, and correct the plan until you agree with it. This is the cheapest moment to change your mind.
4. Choose **Start Implementation** to let the agent do the work, or **Open in Editor** to save the plan as a file.

Look for these things in a plan:

- Does it name the right files?
- Is there a step that checks the result, such as running the tests?
- Does it do something that you did not ask for?

## Let the agent work

In agent mode, Copilot decides which files to change, edits them, and runs commands. If a test fails, it reads the message and tries again.

While it works, you can:

- **allow or reject each command.** By default Copilot asks before it runs one. Read the command before you allow it, above all if it deletes, installs, or sends something.
- **send another message** to change its direction.
- **undo** an edit that you do not want.

> [!TIP]
> Commit before you start an agent. Then `git diff` shows exactly what it changed, and `git restore .` takes your files back to the last commit. New files stay, so check `git status` too.

## What to give an agent

Good first tasks have a clear end, and a way to check it:

- Add an option to a command-line tool, with tests that describe it.
- Rename something in many files.
- Raise the test coverage of one module.
- Update a library, and fix what breaks.

Keep these for yourself, or go in very small steps: login and permissions, payments, deleting data, and code that nobody on the team understands. An agent can help you read that code. It should not be the only one who understood it.

## Review the result

The agent saying "All tests pass" is not a review. Check it yourself:

1. Run the tests on your own.
2. Read the whole diff, and start with the tests. Was one deleted, skipped, or changed so that it passes?
3. Look for errors that are caught and hidden.
4. Look for extra files, extra packages, and changes that you did not ask for.
5. If you cannot explain a part, ask Copilot why it is there, or remove it.

## Common mistakes

- **One prompt for a whole feature.** Five small tasks that you can review beat one large change that you cannot.
- **No way to check.** Without a test or a command to run, the agent stops when the code looks finished.
- **Allowing everything.** Turning off all questions saves seconds, and one wrong command can cost a day.

## Check yourself

1. When is Plan a better start than Agent?
2. Why should you commit before you start an agent?
3. The agent says that all tests pass. What do you look at first in the diff?

<details>
<summary>Answers</summary>

1. When the task is large or unclear, so that a wrong direction would waste a lot of work.
2. So that you can see exactly what it changed, and undo it.
3. The tests. Check that none was deleted, skipped or weakened.

</details>

**Practice:** [Exercise 4: Give an agent a task](../exercises/04-agent-task/README.md)

## Read more

- [Using plan mode in your IDE](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-plan-mode)
- [Using agent mode in your IDE](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode)

---

Previous: [3. Chat and prompts](03-chat-and-prompts.md) · [Course overview](README.md) · Next: [5. Copilot CLI](05-copilot-cli.md)
