---
name: add-example
description: Adds a new example function to this repository, in Python or JavaScript, with documentation, a demo line and tests. Use when asked to add or scaffold an example under examples/.
---

# Add an example

1. Find out what the function should do and which language to use. If either is unclear, ask before writing code.
2. Read the existing code in `examples/python/basics.py` or `examples/javascript/basics.js` and follow its style.
3. Add the function:
   - Python: type hints and a docstring with `Args`, `Returns` and `Raises`.
   - JavaScript: a JSDoc comment, and an entry in `module.exports`.
4. Add a line that shows the result to the demo at the bottom of the file.
5. Add tests next to the existing ones: a typical case, the limits (empty, zero, one item, a tie), and wrong input. Follow the `generate-tests` skill.
6. Run the tests and the linters listed in `AGENTS.md`. Fix what they find.
7. Reply with the function, the cases you tested, and anything you were unsure about.

Do not add a package for something the standard library can do.
