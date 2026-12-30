# Branch Naming Guidelines

When creating a new branch, please follow this naming convention to maintain consistency and clarity in communication regarding the nature of changes.

## Main Branch

`main` holds the reviewed version of the course, examples and exercises. Do **not** commit to it directly. Create a branch from `main` and open a pull request.

## Contributing Branches

These branches are open for contributions from all contributors. Follow these naming conventions when creating a new branch:

| Branch Name  | Description                                                                                            |
| ------------ | ------------------------------------------------------------------------------------------------------ |
| `feat/x`     | A branch for adding new features or enhancing functionality. Replace `x` with a short description.     |
| `fix/x`      | A branch for fixing bugs. Replace `x` with a description of the issue being addressed.                 |
| `docs/x`     | A branch for documentation updates. Replace `x` with a description of the documentation being updated. |
| `style/x`    | A branch for code style changes (formatting, spacing, etc.). Replace `x` with the style change.        |
| `refactor/x` | A branch for code refactoring that doesn’t change functionality. Replace `x` with a description.       |
| `perf/x`     | A branch for performance improvements. Replace `x` with the specific performance enhancement.          |
| `test/x`     | A branch for adding or modifying tests. Replace `x` with the test being added or modified.             |
| `chore/x`    | A branch for routine tasks or maintenance (e.g., upgrading dependencies). Replace `x` with the task.   |

## Examples

Here are a few examples of valid branch names:

- `feat/code-review-exercise` - Add an exercise about code review.
- `fix/group-by-keys` - Fix how the `groupBy` example handles unusual keys.
- `docs/plan-prices` - Update the plan prices.
- `style/formatting` - Code style formatting changes.
- `refactor/check-exercises` - Simplify the exercise checker.
- `test/debounce` - Tests for the `debounce` example.
- `chore/dependencies` - Update dependencies.
