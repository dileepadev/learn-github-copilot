"""One solution for exercise 1."""

import re
import unicodedata


def slugify(text: str) -> str:
    """Turn a title into the last part of a web address."""
    decomposed = unicodedata.normalize("NFKD", text)
    plain = "".join(c for c in decomposed if not unicodedata.combining(c))
    return re.sub(r"[\W_]+", "-", plain.lower()).strip("-")


def truncate(text: str, limit: int) -> str:
    """Shorten text to at most `limit` characters."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def initials(name: str) -> str:
    """Return the first letter of each word in a name, in capitals."""
    return "".join(word[0].upper() for word in name.split())
