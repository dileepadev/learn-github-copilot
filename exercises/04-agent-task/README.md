# Exercise 4: Give an agent a task

**Goal:** plan a change with Copilot, let an agent make it, and review the result like a pull request.

[expenses.py](expenses.py) adds up expenses from a CSV file:

```bash
uv run python exercises/04-agent-task/expenses.py exercises/04-agent-task/expenses.csv
```

It needs three new features:

1. `--category NAME` counts only one category. Capital letters do not matter.
2. `--by-month` prints a total for each month before the final total, oldest month first:

   ```text
   2026-10: 60.50
   2026-11: 40.95
   2026-12: 79.05
   Total: 180.50
   ```

3. An amount that is not a number stops the program with exit code 1, prints nothing to standard output, and names the line of the file in the error message.

## Steps

1. Commit your work, so that you can undo everything the agent does.
2. Start in **Plan** mode. Describe the three features in your own words, name the files, and say which command shows that the work is done:

   ```bash
   uv run pytest exercises/04-agent-task
   ```

3. Read the plan. Change it where you disagree. For example, tell Copilot not to change `test_expenses.py`.
4. Start the implementation, and read each command before you allow it.
5. When the agent says it is done, do not believe it yet. Run the tests yourself, then read the whole change:

   ```bash
   git diff
   ```

6. Look for these problems, which are common in the work of agents:
   - a test that was changed, skipped or deleted
   - an error that is caught and hidden
   - code or files that you did not ask for
   - a new package that is not needed

## Think about it

- What did the plan miss that you only saw in the code?
- What would you write in the first prompt next time?

You can also do this exercise with Copilot CLI, or push your fork and assign an issue to Copilot on GitHub.

[Solution](../solutions/04-agent-task/expenses.py) · [All exercises](../README.md) · Next: [Exercise 5](../05-create-a-skill/README.md)
