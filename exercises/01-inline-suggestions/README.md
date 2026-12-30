# Exercise 1: Inline suggestions

**Goal:** complete three functions with inline suggestions, and notice how much the comment matters.

## Steps

1. Open [text_tools.py](text_tools.py). Each function has a description but no code.
2. In `slugify`, delete the line `raise NotImplementedError` and wait for a suggestion.
3. Read the whole suggestion before you accept it with `Tab`. Ask yourself:
   - Does it handle every sentence in the description?
   - What happens with an empty string?
4. Do the same for `truncate` and `initials`. This time, look at more than one suggestion before you choose. In VS Code, use `Alt`+`]` and `Alt`+`[` (`Option` on a Mac).
5. Run the check from the root of the repository:

   ```bash
   uv run pytest exercises/01-inline-suggestions
   ```

6. If a test fails, do not fix the code by hand yet. Add a comment that describes the missing case, delete the wrong lines, and see if the next suggestion is better.

## Think about it

- Which sentence in a description did Copilot miss most often?
- Delete the description of one function and ask for a suggestion again. What changes?

## Tips

- `truncate` has two easy mistakes: the "…" counts towards the limit, and there must be no space before it.
- Copilot also uses your open files. Open [test_text_tools.py](test_text_tools.py) in another tab and compare the suggestions.

[Solution](../solutions/01-inline-suggestions/text_tools.py) · [All exercises](../README.md) · Next: [Exercise 2](../02-write-tests/README.md)
