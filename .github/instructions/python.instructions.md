---
applyTo: "**/*.py"
---

# Python

- Support Python 3.11 and later. Use only the standard library in examples and exercises.
- Add type hints to every function outside of tests.
- `ruff` formats and lints the code. Do not disable a rule without a comment that says why.
- Give public functions a docstring. In `examples/`, include `Args`, `Returns` and `Raises` where they apply.
- Write tests with `pytest`. Use `pytest.mark.parametrize` for similar cases, and `pytest.raises` for errors.
- Import modules by name, as in `from basics import factorial`. The search path is set in `pyproject.toml`, so never change `sys.path` in a test.
