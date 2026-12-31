# Changelog

All notable changes to this project are documented in this file.

Changes are organized into the following categories:

- **Added:** New features or functionality introduced to the project.
- **Changed:** Modifications to existing functionality that do not add new features.
- **Fixed:** Bug fixes that resolve issues or correct unintended behavior.
- **Removed:** Features or components that have been removed from the project.

## [Unreleased]

- Changes for the next release are available in development branches.

## [v0.1.0] - 2026-12-31

First release.

Known limits:

- The hook, skills, agent and exercises were tested without Copilot, not in a live Copilot session.
- Facts were checked against the official documentation on 30 December 2026. Copilot changes often.

### Added - v0.1.0

- A course with ten modules, a glossary, and a page that translates older Copilot names to current ones.
- Five exercises with checks and solutions: inline suggestions, writing tests, finding bugs, giving an agent a task, and creating a skill.
- Working Copilot customizations: two skills, a custom agent, a hook that blocks git commands that lose work, the Microsoft Learn MCP server, and setup steps for the cloud agent.
- Checks for Markdown, links, code, exercises and customization files on every pull request, and a weekly check of external links.
- Issue and pull request templates, a code of conduct, a security policy, and guides for contributors.

### Changed - v0.1.0

- The README describes the course and shows the correct license, MIT.
- The JavaScript tests use the test runner of Node.js. Run them with `node --test examples/javascript/tests/*.test.js`.

### Fixed - v0.1.0

- `isPrime` returned `true` for fractions and `NaN`, and never finished for `Infinity`.
- `groupBy` dropped items in groups named `constructor`, `prototype` or `__proto__`.
- `most_frequent` gave different answers for a tie between strings.
- `factorial` failed for large numbers.

### Removed - v0.1.0

- The two prompt files. Skills replace them, because prompt files stop working in VS Code in February 2027.

<!-- e.g., -->
<!-- Unreleased -->
<!-- v2.0.0 -->
<!-- v0.1.0 -->
<!-- v0.0.1 -->

[Unreleased]: https://github.com/dileepadev/learn-github-copilot/branches
[v0.1.0]: https://github.com/dileepadev/learn-github-copilot/releases/tag/v0.1.0
