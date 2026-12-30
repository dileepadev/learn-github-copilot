# 3. Chat, and prompts that work

Last checked: 30 December 2026

After this module you can:

- ask Copilot about your code, with the right context
- write a prompt that gets a useful answer the first time
- know when to start a new chat

## Ask about your code

Open Copilot Chat in VS Code with `Ctrl`+`Alt`+`I` on Windows and Linux, or `Ctrl`+`Cmd`+`I` on macOS. Choose **Ask** in the dropdown at the bottom of the chat. In this mode Copilot answers but does not change your files.

Try it with this repository:

```text
What does groupBy in #file:basics.js do when the key is "constructor"?
```

Chat can see the file that is open in your editor. Add more with **Add Context**, or by typing `#`:

| Type | To add |
| --- | --- |
| `#file` | A file |
| `#selection` | The code you selected |
| `#sym` | A function, class or other symbol |

A few **slash commands** are shortcuts for common requests:

| Command | Does |
| --- | --- |
| `/explain` | Explains the code in the open file |
| `/fix` | Suggests a fix for a problem in the selected code |
| `/tests` | Writes tests for the selected code |
| `/new` | Starts a new project |
| `/help` | Shows what else you can do |

The names differ a little between editors. Type `/` to see what yours has.

## The parts of a good prompt

A **prompt** is what you type. Copilot knows only what is in the prompt, the context and its instructions. It does not know what you discussed with your team this morning.

| Part | Question it answers | Example |
| --- | --- | --- |
| Goal | What should exist at the end? | Add a `--category` option to `expenses.py` |
| Context | What should it look at? | Follow the style of the `FILE` argument |
| Rules | What must be true, or must not happen? | Ignore capital letters. Do not add a package. |
| Done | How can it check itself? | `uv run pytest exercises/04-agent-task` passes |

Compare:

```text
make the expenses tool better
```

```text
Add a --category option to expenses.py that counts only one category.
Ignore capital letters. If nothing matches, print "Total: 0.00".
Follow the style of the existing argument, and do not add a package.
You are done when `uv run pytest exercises/04-agent-task -k category` passes.
```

You do not need all four parts for a quick question. You need all four when Copilot will change files.

## Five habits

1. **Start general, then add the details**, with the most important one first.
2. **Give an example** of the input and the output you expect. One example often says more than three sentences.
3. **Split big tasks.** Ask for the data model, then the function, then the page.
4. **Say what "it" is.** "Fix `parse_amount`" is better than "fix it".
5. **Ask what Copilot is unsure about.** "List what you assumed" often shows where the answer is weak.

## When the answer is wrong

Do not repeat the same question louder. Say what is wrong and what you expected:

```text
truncate("Hello world", 7) returns "Hello …". There must be no space before the "…".
The expected result is "Hello…".
```

If two corrections do not help, start a new chat. Everything in a chat is sent again with each message, so old mistakes keep influencing the answer, and a long chat costs more credits. **One task, one chat** is a good rule.

## Common mistakes

- **Asking a leading question.** "This is thread-safe, right?" invites a yes. Ask "Under which conditions is this not thread-safe?"
- **Adding the whole project as context.** Choose the two or three files that matter.
- **Pasting secrets.** Never put passwords, keys or customer data in a prompt. [Module 10](10-review-and-safety.md) has more about this.

## Check yourself

1. Name the four parts of a prompt that asks for a change.
2. Why does it help to start a new chat for a new task?
3. Rewrite "write tests for this" so that the result is more useful.

<details>
<summary>Answers</summary>

1. The goal, the context, the rules, and how to check that it is done.
2. Old messages influence the answer and are paid for again with every message.
3. For example: "Write pytest tests for `shipping_cents`. Take the expected values from the docstring, not from the code. Test both sides of every limit, and invalid weights."

</details>

**Practice:** [Exercise 2: Write tests](../exercises/02-write-tests/README.md) and [Exercise 3: Find the bugs](../exercises/03-find-the-bugs/README.md)

## Read more

- [Prompt engineering for GitHub Copilot Chat](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering)
- [Asking GitHub Copilot questions in your IDE](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/chat-with-copilot/chat-in-ide)
- [GitHub Copilot Chat cheat sheet](https://docs.github.com/en/copilot/reference/chat-cheat-sheet)

---

Previous: [2. Set up and inline suggestions](02-inline-suggestions.md) · [Course overview](README.md) · Next: [4. Plan mode and agent mode](04-plan-and-agent-mode.md)
