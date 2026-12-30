---
name: changelog-entry
description: Adds an entry to CHANGELOG.md for the changes on the current branch. Use when asked to update the changelog, or to describe changes for a release.
---

# Changelog entry

1. Run `git diff main...HEAD --stat`, then read the diff of the files that matter. Do not rely on commit messages alone.
2. Open `CHANGELOG.md` and find the `## [Unreleased]` section. Never edit a section that already has a version number.
3. Pick the heading: **Added**, **Changed**, **Fixed** or **Removed**. Create it if it is missing, in that order.
4. Write one line for each change that a reader of the course would notice. Leave out refactoring and formatting.
   - Good: `- Exercise 2 now also checks the price limits for members.`
   - Bad: `- Updated check_tests.py.`
5. If nothing on the branch matters to readers, say so and change nothing.
6. Show the lines you added.
