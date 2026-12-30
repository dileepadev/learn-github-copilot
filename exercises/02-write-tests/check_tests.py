"""Check how good the tests in test_shipping.py are.

Your tests must pass for the correct code, and at least one of them must fail for
each broken copy. Run from the root of the repository:

    uv run python exercises/02-write-tests/check_tests.py

The list of broken copies in this file gives the answer away, so read it last.
"""

import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Each broken copy: a hint for the learner, the correct code, and the broken code.
BROKEN = [
    ("the 1 kg limit", "weight_kg <= 1:", "weight_kg < 1:"),
    ("the 5 kg limit", "elif weight_kg <= 5:", "elif weight_kg <= 6:"),
    (
        "the 5 kg limit for members",
        "express and weight_kg <= 5",
        "express and weight_kg < 5",
    ),
    ("part of an extra kilogram", "math.ceil", "math.floor"),
    ("the express price", "cost * 2", "cost"),
    ("members and express", "member and not express and", "member and"),
    ("members and heavy parcels", "not express and weight_kg <= 5", "not express"),
    ("a weight of zero", "weight_kg <= 0", "weight_kg < 0"),
]


def tests_pass(source: str) -> bool:
    """Run the learner's tests against this version of shipping.py."""
    with tempfile.TemporaryDirectory() as folder:
        tests = (HERE / "test_shipping.py").read_text(encoding="utf-8")
        Path(folder, "shipping.py").write_text(source, encoding="utf-8")
        Path(folder, "test_shipping.py").write_text(tests, encoding="utf-8")
        command = [sys.executable, "-m", "pytest", "-q", "--rootdir", folder, folder]
        result = subprocess.run(command, cwd=folder, capture_output=True, text=True)
    if result.returncode not in (0, 1):
        sys.exit(f"The tests could not run:\n\n{result.stdout}{result.stderr}")
    return result.returncode == 0


def main() -> int:
    correct = (HERE / "shipping.py").read_text(encoding="utf-8")
    broken = []
    for hint, old, new in BROKEN:
        if correct.count(old) != 1:
            sys.exit("shipping.py was changed. Restore it: git restore shipping.py")
        broken.append((hint, correct.replace(old, new)))

    if not tests_pass(correct):
        print("A test fails for the correct code. Fix it first: pytest shows which.")
        return 1

    with ThreadPoolExecutor(max_workers=4) as pool:
        survived = list(pool.map(tests_pass, [source for _, source in broken]))
    for (hint, _), missed in zip(broken, survived, strict=True):
        print(f"{'MISSED' if missed else 'caught'}  a bug in {hint}")
    print(f"\nYour tests caught {survived.count(False)} of {len(broken)} bugs.")
    return 1 if any(survived) else 0


if __name__ == "__main__":
    sys.exit(main())
