# 2. Set up and inline suggestions

Last checked: 30 December 2026

After this module you can:

- set up Copilot in your editor
- accept, reject and compare suggestions
- write code and comments that lead to better suggestions

## Set up

### VS Code

1. Install [Visual Studio Code](https://code.visualstudio.com/).
2. Open a project folder, and trust it if you know the code. Copilot cannot work in a folder that you do not trust.
3. Select the Copilot icon in the status bar at the bottom, and sign in with your GitHub account. If you have no plan, you start with Copilot Free.
4. Check that the icon shows Copilot as active.

On the Free, Pro, Pro+ and Max plans, GitHub may use what you send to train AI models, unless you turn that off. [Module 10](10-review-and-safety.md#your-code-and-your-data) shows how.

### Other editors

| Editor | How |
| --- | --- |
| JetBrains IDEs | Install the **GitHub Copilot** plugin, restart, then **Tools** > **GitHub Copilot** > **Login to GitHub** |
| Visual Studio, Eclipse, Xcode, Vim | Follow the [installation guide](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/set-up-copilot/install-copilot-extension) and choose your editor at the top |

## Your first suggestion

1. Create a file named `dates.js`.
2. Type this line and wait a moment:

   ```javascript
   function daysBetween(start, end) {
   ```

3. Copilot shows the rest of the function in gray. This is an **inline suggestion**. Nothing has changed in your file yet.
4. Read it, then press `Tab` to accept it or `Esc` to reject it.

| Action in VS Code | Windows and Linux | macOS |
| --- | --- | --- |
| Accept | `Tab` | `Tab` |
| Reject | `Esc` | `Esc` |
| Accept only the next word | `Ctrl`+`→` | `Cmd`+`→` |
| Next or previous suggestion | `Alt`+`]` or `Alt`+`[` | `Option`+`]` or `Option`+`[` |

You can also move the mouse over a suggestion to see these actions as buttons.

Copilot also suggests **next edits**. When you change something, such as the name of a parameter, it predicts where you will need to edit next and shows a mark there. Press `Tab` to go to the place, and `Tab` again to accept.

## Get better suggestions

Copilot looks at the text around your cursor and at other files you have open. You control both.

**Say what you want before you start.** Compare these two:

```python
def truncate(text, limit):
```

```python
def truncate(text: str, limit: int) -> str:
    """Shorten text to at most `limit` characters.

    If text is cut, end it with "…", which counts towards the limit.
    Raise ValueError if limit is less than 1.
    """
```

The first one forces Copilot to guess. The second one answers its questions: what counts towards the limit, and what happens with bad input.

Other things that help:

- Use names that say what a thing is. `days_until_renewal` leads to better code than `d`.
- Add type hints in languages that have them.
- Open the files that matter, and close those that do not.
- Write the first one or two items of a pattern by hand. Copilot follows your example.

## Read before you accept

These two functions from the [examples](../examples/) of this repository were suggested by Copilot, passed their first tests, and were wrong:

```javascript
function isPrime(n) {
  if (n < 2) return false;
  for (let i = 2; i <= Math.sqrt(n); i++) {
    if (n % i === 0) return false;
  }
  return true;
}
```

`isPrime(2.5)` returns `true`, and `isPrime(Infinity)` never finishes.

```python
def most_frequent(items):
    return max(set(items), key=items.count)
```

With a tie between strings, this gives a different answer from one run to the next.

Before you press `Tab`, ask three questions:

1. What happens with nothing, zero, or one item?
2. What happens with input that should not be there?
3. Do I understand every line?

## Common mistakes

- **Accepting a long suggestion after reading the first line.** Accept it word by word, or ask for a smaller piece.
- **Fighting with bad suggestions.** If the third one is still wrong, write a better comment or a line of code by hand.
- **Leaving a wrong comment in the file.** Copilot believes it.

## Check yourself

1. Where does Copilot get the information for an inline suggestion?
2. What is a next edit suggestion?
3. A suggestion is almost right. What can you do besides accepting it and fixing it?

<details>
<summary>Answers</summary>

1. From the code around your cursor and from other open files.
2. A prediction of where you need to edit next, based on the change you just made.
3. Accept only the first words, look at the other suggestions, or make the comment more exact and ask again.

</details>

**Practice:** [Exercise 1: Inline suggestions](../exercises/01-inline-suggestions/README.md)

## Read more

- [Inline suggestions in VS Code](https://code.visualstudio.com/docs/editing/ai-powered-suggestions)
- [Getting code suggestions in your IDE](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/get-ide-code-suggestions)
- [Set up Copilot in VS Code](https://code.visualstudio.com/docs/setup/copilot)

---

Previous: [1. What GitHub Copilot is](01-what-copilot-is.md) · [Course overview](README.md) · Next: [3. Chat and prompts](03-chat-and-prompts.md)
