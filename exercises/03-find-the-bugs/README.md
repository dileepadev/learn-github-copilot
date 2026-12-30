# Exercise 3: Find the bugs

**Goal:** use Copilot as a reviewer, and check its answer.

[orders.py](orders.py) runs without errors, but it has five bugs. One of them is a security problem. Every description in the file is correct, so the code is what needs to change.

## Steps

1. Read `orders.py` yourself first and write down what looks wrong. Do not open `test_orders.py` yet, because it gives the bugs away.
2. Ask Copilot to review the file. Use a new chat in **Ask** mode, so that it does not change anything:

   ```text
   Review #file:orders.py. Compare each function with its docstring. List every bug
   with the line, an input that shows it, and the result you expect. Do not suggest
   style changes and do not fix anything yet.
   ```

3. Compare the two lists. For each finding, decide whether you believe it. Copilot can report a bug that is not there, and it can miss one that is.
4. Fix the bugs, by hand or with Copilot, one at a time.
5. Run the check:

   ```bash
   uv run pytest exercises/03-find-the-bugs
   ```

## Think about it

- Did Copilot find something that you missed? Did you find something that it missed?
- Did it report anything that is not a bug?
- Ask the same question in a new chat. Do you get the same list?

[Solution](../solutions/03-find-the-bugs/orders.py) · [All exercises](../README.md) · Next: [Exercise 4](../04-agent-task/README.md)
