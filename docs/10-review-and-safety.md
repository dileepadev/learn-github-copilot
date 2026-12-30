# 10. Review AI-written code and work safely

Last checked: 30 December 2026

After this module you can:

- review code that Copilot wrote, in a fixed order
- recognize mistakes that are typical for AI
- protect your secrets, your data and your computer

## You are the author

When you commit code, it is yours, whoever typed it. If it fails at night, "Copilot wrote it" does not help anyone. A simple rule: **do not commit code that you cannot explain.**

## Review in this order

1. **Run it.** Do the tests, the linter and the build pass on your computer?
2. **Read the tests.** Do they check what you asked for? Was one removed, skipped or weakened?
3. **Check the purpose.** Does the change solve your problem, and only your problem?
4. **Check the limits.** Nothing, zero, one, very many, wrong type, no network, two at the same time.
5. **Check the dependencies.** See the next section.
6. **Check security.** Input from outside, permissions, secrets, and what is written to logs.
7. **Read it as the next person.** Will someone understand it in six months?

Start with the quick checks. If step 1 fails, you do not need to read the rest yet.

Copilot can help with your review. Use a new chat, so that it does not defend its own work:

```text
Review the changes on this branch compared to main. List only problems that can cause
a wrong result, a crash or a security risk. For each one, give an input that shows it.
```

## Typical mistakes of AI

| Mistake | How to notice it |
| --- | --- |
| A function or option that does not exist | Search for it in the official documentation |
| A package that does not exist, or a fake one with a similar name | Look at its page: who publishes it, since when, how many people use it? |
| An old way of doing something | Compare it with the current documentation |
| A test that checks nothing | Break the code on purpose. The test must fail. |
| An error that is caught and hidden | Search the diff for `except`, `catch` and `ignore` |
| A comment that does not match the code | Read both |
| Extra work that nobody asked for | Compare the list of changed files with your request |

The third exercise in this repository has five bugs of this kind. The [first examples](../examples/) had some too, and they had passed their tests.

## Your code and your data

**Training.** On Copilot Free, Pro, Pro+ and Max, GitHub may use your prompts, the answers and the code around them to train AI models. To turn this off:

1. On GitHub, select your profile picture, then **Copilot settings**.
2. Set **Allow GitHub to use my data for AI model training** to **Disabled**.

GitHub does not use the data of Business and Enterprise customers for training.

**Code from public projects.** Sometimes a suggestion is the same as public code, which may have a license with conditions. In the same settings, **Suggestions matching public code** lets you block these suggestions. If you allow them, Copilot can show you where the code comes from.

**Work rules.** Ask your employer which AI tools you may use, and with which data, before you open company code.

## Secrets

- Never put passwords, keys or customer data in a prompt, an issue, or an instructions file.
- Keep secrets out of the project folder. An agent can read the files that you can read.
- `.gitignore` does not hide a file from an agent.
- Business and Enterprise plans have **content exclusion**, which tells Copilot to ignore files. GitHub says that it is a guardrail, and not a security boundary. An agent can still reach a file indirectly, for example through a script.
- If a secret was sent, do not hope for the best. Replace it.

## Agents

- **Trust.** Open unknown projects in restricted mode first. A project can contain instructions, hooks and MCP servers for your Copilot.
- **Prompt injection.** Web pages, issues and files can contain text that is written for the agent, not for you. Be careful when an agent reads content from strangers and can also run commands or send data.
- **Permissions.** Allow single commands, not everything. Use an account that can do only what the task needs.
- **Isolation.** For long tasks without questions, use a container, a cloud sandbox, or a separate computer.
- **A way back.** Commit before you start. Protect `main`, so that every change needs a pull request.

## When not to use Copilot

- You are learning something, and writing it yourself is the point. Ask for a hint, or for a review of your attempt.
- You cannot judge the result, and a mistake would hurt someone.
- Your rules do not allow it.
- Typing it is faster than describing it.

## Common mistakes

- **Reviewing 800 lines in five minutes.** Ask for smaller changes.
- **Asking the same chat whether its code is correct.** It tends to agree with itself.
- **Relying on one protection.** Reviews, tests, permissions and branch protection each stop different mistakes.

## Check yourself

1. Which files do you read first in a change from an agent?
2. Copilot suggests a package that you do not know. What do you do?
3. Is content exclusion enough to protect a file with passwords?

<details>
<summary>Answers</summary>

1. The tests, to see whether they check what you asked for and whether one was weakened or removed.
2. Look at its page before you install it: the name, the publisher, its age, its use, and its license. Also ask whether you need it.
3. No. It is a guardrail. Keep passwords out of the project, and change any that were exposed.

</details>

**Practice:** go back to [Exercise 3: Find the bugs](../exercises/03-find-the-bugs/README.md) and review the file in the order of this module.

## Read more

- [Review AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)
- [Manage your personal Copilot settings](https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies)
- [Content exclusion](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion)
- [Security in VS Code agents](https://code.visualstudio.com/docs/agents/run/security)

---

Previous: [9. Models, cost and Microsoft Foundry](09-models-cost-and-foundry.md) · [Course overview](README.md)
