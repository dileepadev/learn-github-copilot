# Exercise 5: Create a skill

**Goal:** write down a task that you repeat, so that Copilot does it your way every time.

You will create a skill that adds an entry to the changelog of this repository.

## Steps

1. Look at a skill that is already here: [generate-tests](../../.github/skills/generate-tests/SKILL.md). It has a header with a name and a description, then the steps.
2. Create the file `.github/skills/changelog-entry/SKILL.md`. Start with this header and write your own description:

   ```markdown
   ---
   name: changelog-entry
   description: What the skill does. Use when ...
   ---
   ```

3. Write the steps as a list. Think about what a new colleague would get wrong:
   - Which section of [CHANGELOG.md](../../CHANGELOG.md) do new entries go in?
   - Which headings are allowed?
   - Which changes are not worth an entry?
4. Check the file:

   ```bash
   uv run python exercises/05-create-a-skill/check_skill.py
   ```

5. Commit it, then try it. Make a small change in the repository, start a new chat in agent mode, and type:

   ```text
   /changelog-entry
   ```

6. Try again without the name, to see if Copilot picks the skill by its description:

   ```text
   Update the changelog for my change.
   ```

7. Improve the steps until you like the result. Then undo the test entry.

If your editor does not find the skill, try Copilot CLI, which all plans include. The [plans page](https://docs.github.com/en/copilot/get-started/plans) lists some chat skills in editors as not included in the Free plan.

In Copilot CLI, run `/skills reload` after you change a skill, or start a new session.

## Think about it

- Did Copilot use the skill in step 6? If not, what is missing in the description?
- Which of your steps made the biggest difference?

[Solution](../solutions/05-create-a-skill/changelog-entry/SKILL.md) · [All exercises](../README.md)
