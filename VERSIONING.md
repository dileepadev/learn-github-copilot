# Versioning

This project follows a versioning pattern similar to [Semantic Versioning](https://semver.org/) (SemVer) for managing releases.

## Table of Contents

- [Versioning](#versioning)
  - [Table of Contents](#table-of-contents)
  - [Format](#format)
    - [Examples](#examples)
  - [Release Process](#release-process)
    - [Typical Steps](#typical-steps)
  - [Questions or Issues?](#questions-or-issues)

## Format

Version numbers follow the structure:

`MAJOR.MINOR.PATCH`

This is a course, so the parts mean:

- **MAJOR** – The course is reorganized, or old links and exercises stop working
- **MINOR** – New modules, examples or exercises, or a rewrite of a module
- **PATCH** – Corrections, updated facts, and small improvements

While the version starts with `0`, a minor release can also move or rename pages.

### Examples

- `0.1.0` – First release
- `0.2.0` – Adds a module about the Copilot SDK
- `0.2.1` – Corrects a plan price

## Release Process

All notable changes are documented in the [CHANGELOG.md](CHANGELOG.md) file.

### Typical Steps

1. Merge everything planned for the release, and check that CI passes on `main`
2. Move the entries in `CHANGELOG.md` from **Unreleased** to a section with the version and date:
   - **Added**, **Changed**, **Fixed**, **Removed**
3. Set the same version in `pyproject.toml`, then run `uv lock`
4. Commit on a `chore/release-vX.Y.Z` branch and merge it with a pull request
5. Tag the merged commit on `main`:

   ```bash
   git tag v0.2.0
   git push origin v0.2.0
   ```

6. Create a GitHub release and paste the changelog section

## Pre-release Versions

For beta or release candidates, we use suffixes:

- `0.2.0-beta.1` – Beta release
- `1.0.0-rc.1` – Release candidate

These versions are intended for testing and may not be fully stable.

## Viewing Tags & Differences

List all version tags:

```bash
git tag
```

View differences between versions:

```bash
git log v0.1.0..v0.2.0
```

## Questions or Issues?

If you have questions about the versioning strategy or encounter version-related problems, feel free to open an issue on the [GitHub repository](https://github.com/dileepadev/learn-github-copilot/issues).
