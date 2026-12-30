# 6. Cloud agent and code review on GitHub

Last checked: 30 December 2026

After this module you can:

- give Copilot an issue, and get a pull request back
- write an issue that an agent can finish
- use Copilot as a reviewer

## Hand over an issue

Copilot can work on GitHub's computers while you do something else. This is called **Copilot cloud agent**.

1. Open an issue in a repository that you can write to.
2. Under **Assignees**, choose **Copilot**.
3. Add extra instructions if you want, such as files to look at. You can also choose another base branch.

Copilot creates a branch, opens a draft pull request, works, and asks for your review when it is done. The session log shows what it did and why.

Copilot reads the title, the description and the comments that exist **when you assign it**. It does not see comments that you add to the issue later. Write those on the pull request, and mention `@copilot`.

You can also start without an issue. Open the **Agents** tab of a repository, or [github.com/copilot](https://github.com/copilot), and describe the task. This starts a conversation, and you decide when it becomes a pull request.

| You start from | Copilot runs in | Pull request |
| --- | --- | --- |
| An issue, or `@copilot` in a pull request | GitHub Actions | Always |
| A prompt on the website | A **cloud sandbox**, or GitHub Actions if you choose it | When you ask for one |

A cloud sandbox is an isolated computer that GitHub starts for one session. All of this uses AI credits, and also GitHub Actions minutes or sandbox time.

> [!NOTE]
> GitHub's pages do not agree about the Free plan. The plans page says that Copilot in the cloud works on all plans, and the settings page says that the cloud agent needs a paid plan. If you do not see **Copilot** under **Assignees**, your plan or your settings do not include it.

## Write an issue that an agent can finish

An issue is a prompt. The four parts from [module 3](03-chat-and-prompts.md) apply here too:

```markdown
The `expenses.py` tool should be able to count only one category.

- Add an option `--category NAME`. Ignore capital letters.
- If nothing matches, print `Total: 0.00`.
- Follow the style of the existing `file` argument.
- Do not change the existing tests, and do not add a package.

Done when `uv run pytest exercises/04-agent-task -k category` passes.
```

Good tasks for the cloud agent are small bugs, missing tests, documentation, and repeated changes in many files. Large designs, unclear requirements and urgent security problems need a person.

If the agent has to guess how to install your project, help it with a file named `.github/workflows/copilot-setup-steps.yml`. It installs what your project needs before Copilot starts, for sessions that run on GitHub Actions. [This repository has one](../.github/workflows/copilot-setup-steps.yml).

## What the cloud agent cannot do

GitHub limits it on purpose:

- It can push to one branch only, and it follows your branch protection rules.
- It cannot approve or merge a pull request, or mark it as ready.
- Workflows do not run on its changes until someone chooses **Approve and run workflows**.
- Its access to the internet is limited by a firewall.
- If a repository requires approvals, the approval of the person who asked Copilot does not count.

Before it finishes, it checks its own code for security problems, leaked secrets, and packages with known problems. This helps, but it does not replace your review.

Look carefully at changes in `.github/workflows/` before you approve a run. Workflows can have access to secrets.

## Ask Copilot for a review

1. Open a pull request.
2. Under **Reviewers**, find **Copilot** and choose **Request**.
3. Read the comments, which arrive after a short time. Apply a suggestion, reply, or choose **Fix with Copilot** to let the cloud agent do it.

Good to know:

- By default, a Copilot review is a comment. It does not approve anything.
- After you push changes, Copilot does not look again by itself. Ask for a new review next to its name.
- Replies are for people. Copilot does not read them.
- Code review on GitHub needs a paid plan.

A review costs AI credits and Actions minutes. The price depends on the **effort level**. GitHub gives these averages:

| Level | About |
| --- | --- |
| Lite | $0.25 |
| Balanced (the default) | $1.50 |
| Max | $10 |

You can also review changes before you push them. Type `/review` in your editor's chat, or in Copilot CLI.

**Use it as a first reader, not as the only one.** Copilot is good at finding forgotten cases and mistakes in details. It does not know whether you are building the right thing.

## Common mistakes

- **Assigning an issue with one sentence.** The agent will fill the gaps with guesses.
- **Merging because the checks are green.** The agent also wrote the tests.
- **Assigning ten issues at once.** You still have to review ten pull requests.

## Check yourself

1. You add an important detail to the issue after you assigned it to Copilot. What happens?
2. Can a Copilot review approve a pull request?
3. Why do workflows wait for a person on a Copilot pull request?

<details>
<summary>Answers</summary>

1. Copilot does not see it. Write it on the pull request and mention `@copilot`.
2. Not by default. It leaves a comment review, which does not count as an approval.
3. Because workflows can reach secrets, and Copilot may have changed the code or the workflow that would run.

</details>

## Read more

- [Kick off a task with Copilot agents](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/kick-off-a-task)
- [Get the best results from the cloud agent](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results)
- [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review)
- [Risks and mitigations for the cloud agent](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)

---

Previous: [5. Copilot CLI](05-copilot-cli.md) · [Course overview](README.md) · Next: [7. Customize Copilot](07-customize.md)
