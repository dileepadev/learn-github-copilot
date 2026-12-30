# Contributing to learn-github-copilot

Thank you for your interest in contributing to [learn-github-copilot](https://github.com/dileepadev/learn-github-copilot)! We welcome contributions, including bug fixes, feature enhancements, documentation improvements, and other general improvements.

## Getting Started

1. **Fork the repository**  
   Fork this repository to your GitHub account. This creates a copy of the repository in your account, allowing you to make changes without affecting the original repository.  
   To fork the repository, click the **Fork** button in the top right corner of this page or click [here to fork the repository](https://github.com/dileepadev/learn-github-copilot/fork).

2. **Clone your fork**  
   Clone your forked repository to your local machine using the following command:

   ```bash
   git clone https://github.com/<your-username>/learn-github-copilot.git
   ```

3. **Create a new branch**  
   Create a new branch for your changes. Follow the [branch naming guidelines](BRANCH_NAMING_GUIDELINES.md).

   ```bash
   git checkout -b your-branch-name
   ```

4. **Make changes and commit**  
   Make your changes and commit them with a descriptive commit message. Follow the [commit message guidelines](COMMIT_MESSAGE_GUIDELINES.md).

   ```bash
   git commit -m "feat: Add a new feature"
   ```

5. **Push your changes**  
   Push your changes to your forked repository.

   ```bash
   git push origin your-branch-name
   ```

6. **Submit a pull request**  
   To submit a pull request:
   - Go to your forked repository.
   - Click the **Compare & pull request** button next to your `your-branch-name`.
   - Add a title and description for your pull request. Follow the [pull request guidelines](PULL_REQUEST_GUIDELINES.md).
   - Click **Create pull request** and remember to add the relevant labels using the [pull request template](.github/PULL_REQUEST_TEMPLATE.md).

## Guidelines

- Keep your pull request focused and avoid unrelated changes.
- Run the checks below before you submit your changes.

### Keep the course accurate

- **Check facts in the [GitHub Docs](https://docs.github.com/en/copilot)** or the [VS Code docs](https://code.visualstudio.com/docs), not in blog posts or from memory. Use [Microsoft Learn](https://learn.microsoft.com/azure/foundry/) for Microsoft Foundry. Link the page you used.
- **Update the "Last checked" date** only when you have checked the whole page.
- **Mark preview features** with "(preview)".
- **Write in plain English.** Use short sentences, and explain a term the first time you use it.
- **Do not copy text** from the documentation. Explain it in your own words.

### Change an exercise

- The starting files must fail the check, and the files in `exercises/solutions/` must pass it.
- A check must never call Copilot, so that everyone can run it.
- Do not fix the bugs in `exercises/03-find-the-bugs/orders.py`. They are the exercise.

### Using AI

You may use Copilot or other AI tools. Review the result as [module 10](docs/10-review-and-safety.md) describes, because you are responsible for it.

### Run the checks

You need [uv](https://docs.astral.sh/uv/) and Node.js 22 or later. Run these from the root of the repository:

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pytest
node --test examples/javascript/tests/*.test.js
uv run python scripts/check_links.py
uv run python scripts/check_customizations.py
uv run python scripts/check_exercises.py
npx --yes markdownlint-cli2
```

Add `--external` to `check_links.py` to check the links to other websites too.
