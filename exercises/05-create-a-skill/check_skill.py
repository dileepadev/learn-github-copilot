"""Check the skill from exercise 5. Run from the root of the repository:

uv run python exercises/05-create-a-skill/check_skill.py

This checks the file, not how well the skill works. Try it in Copilot as well.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / ".github" / "skills" / "changelog-entry" / "SKILL.md"
sys.path.insert(0, str(ROOT / "scripts"))

from check_customizations import Problem, check_skill, frontmatter, require  # noqa: E402


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else SKILL
    try:
        require(path.is_file(), f"not found. Create it at {path}")
        check_skill(path)
        data, body = frontmatter(path)
        require(
            re.search(r"\b(use|when)\b", data["description"], re.IGNORECASE),
            "the description should say when to use the skill, for example "
            '"Use when asked to ...". Copilot reads it to decide.',
        )
        require("CHANGELOG.md" in body, "the steps should name the file, CHANGELOG.md")
        require(
            re.search(r"^\s*(\d+\.|[-*]) ", body, re.MULTILINE),
            "write the steps as a list",
        )
    except Problem as problem:
        print(f"SKILL.md: {problem}")
        return 1
    print("The skill file is valid. Now try it: ask Copilot for a changelog entry.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
