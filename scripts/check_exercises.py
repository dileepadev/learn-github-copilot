#!/usr/bin/env python3
"""Check that every exercise can be solved, and is not solved already.

    uv run python scripts/check_exercises.py

Each check runs twice, on temporary copies: the starting files must fail it, and the
files in exercises/solutions must pass it.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXERCISES = ROOT / "exercises"
SOLUTIONS = EXERCISES / "solutions"
PYTEST = ["-m", "pytest", "-q", "--rootdir", ".", "."]

# What to run in the folder of each exercise that has files to complete.
CHECKS = {
    "01-inline-suggestions": PYTEST,
    "02-write-tests": ["check_tests.py"],
    "03-find-the-bugs": PYTEST,
    "04-agent-task": PYTEST,
}
SKILL_CHECK = EXERCISES / "05-create-a-skill" / "check_skill.py"
SKILL_SOLUTION = SOLUTIONS / "05-create-a-skill" / "changelog-entry" / "SKILL.md"


def run(arguments: list[str], folder: Path) -> tuple[int, str]:
    result = subprocess.run(
        [sys.executable, *arguments],
        cwd=folder,
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )
    return result.returncode, result.stdout + result.stderr


def check(name: str, solved: bool) -> tuple[int, str]:
    """Run the check of one exercise and return its exit code and output."""
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary, name)
        if name in CHECKS:
            shutil.copytree(EXERCISES / name, folder)
            if solved:
                shutil.copytree(SOLUTIONS / name, folder, dirs_exist_ok=True)
            return run(CHECKS[name], folder)
        skill = SKILL_SOLUTION if solved else folder / "SKILL.md"
        return run([str(SKILL_CHECK), str(skill)], ROOT)


def main() -> int:
    names = sorted(path.name for path in EXERCISES.glob("[0-9]*"))
    if names != [*CHECKS, SKILL_CHECK.parent.name]:
        print("The folders in exercises/ and the checks in this script do not match.")
        return 1

    # Start with a few at a time: each one starts Python several times.
    runs = [(name, solved) for name in names for solved in (False, True)]
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda job: check(*job), runs))

    problems = 0
    for (name, solved), (code, output) in zip(runs, results, strict=True):
        what = "solution" if solved else "start"
        # Exit code 1 means that the check ran and failed. Others mean it broke.
        if code == (0 if solved else 1):
            print(f"ok       {name} ({what})")
        else:
            problems += 1
            print(f"PROBLEM  {name} ({what}): exit code {code}\n{output}")
    print(f"{len(names)} exercises, {problems} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
