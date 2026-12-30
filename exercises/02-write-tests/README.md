# Exercise 2: Write tests

**Goal:** get tests from Copilot that find bugs, not tests that only pass.

A test that never fails is worthless. The check for this exercise makes eight copies of the code, each with one bug, and counts how many of them your tests catch.

## Steps

1. Read [shipping.py](shipping.py). The code is correct.
2. Run the check. The one test that is there catches nothing:

   ```bash
   uv run python exercises/02-write-tests/check_tests.py
   ```

3. Open Copilot Chat, add `shipping.py` as context, and start with a weak prompt:

   ```text
   Write tests for this file.
   ```

4. Put the tests in [test_shipping.py](test_shipping.py) and run the check again. Note the score.
5. Now improve the prompt. For example:

   ```text
   Write pytest tests for shipping_cents. Work out each expected value from the
   docstring, not from the code. Test both sides of every limit, every combination
   of express and member that the docstring mentions, and invalid weights.
   ```

6. Keep going until all eight bugs are caught.

If you see "A test fails for the correct code", a test expects the wrong value. Run `uv run pytest exercises/02-write-tests` to see which one.

## Think about it

- Which bugs did the weak prompt miss?
- Why should Copilot work out the expected values from the description and not from the code?

[Solution](../solutions/02-write-tests/test_shipping.py) · [All exercises](../README.md) · Next: [Exercise 3](../03-find-the-bugs/README.md)
