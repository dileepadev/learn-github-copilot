"""Exercise 1: complete these functions with inline suggestions."""


def slugify(text: str) -> str:
    """Turn a title into the last part of a web address.

    Use lowercase letters, and replace each run of characters that are not letters
    or digits with one hyphen. Do not start or end with a hyphen. Drop accents, so
    "Café" becomes "cafe".

    >>> slugify("Hello, World!")
    'hello-world'
    """
    raise NotImplementedError


def truncate(text: str, limit: int) -> str:
    """Shorten text to at most `limit` characters.

    Return the text unchanged if it fits. If not, cut it and end it with "…", which
    counts towards the limit. Leave no space before the "…".

    Raise ValueError if limit is less than 1.

    >>> truncate("Hello world", 8)
    'Hello w…'
    """
    raise NotImplementedError


def initials(name: str) -> str:
    """Return the first letter of each word in a name, in capitals.

    Extra spaces do not matter.

    >>> initials("ada king lovelace")
    'AKL'
    """
    raise NotImplementedError
