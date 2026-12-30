---
name: generate-tests
description: Writes tests for existing code in this repository with pytest or the Node.js test runner. Use when asked to add, improve or complete tests.
---

# Generate tests

1. Read the code and its documentation. Write down what it promises, not only what it does now.
2. List the cases before writing any test:
   - typical input
   - limits: empty, zero, one item, exactly on a boundary, just past it
   - wrong input, and the error it should cause
   - input that must not be changed by the call
3. Write the tests in the existing style:
   - Python: `pytest` in `examples/python/tests/`, with `pytest.mark.parametrize` for similar cases.
   - JavaScript: `node:test` and `node:assert/strict` in `examples/javascript/tests/`.
4. Work out each expected value from the documentation. Never copy it from what the code returns.
5. Run the tests. If one fails, decide whether the test or the code is wrong and say which. Do not change the code or weaken the test to make it pass.
6. Check that the tests can fail: break the code in one place, run them, and undo the change.
7. Reply with the cases covered, and any bug you found.
