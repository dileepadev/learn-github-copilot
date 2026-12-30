"""GitHub Copilot basics: Python examples.

Each function started as a comment that Copilot turned into code. The first
versions looked right and passed their tests, but some had bugs. The notes marked
"Review" say what a careful reader found and changed.

Run the demo with: python examples/python/basics.py
"""

import math
from collections import Counter
from collections.abc import Hashable, Iterable
from typing import Any

# --- Example 1: Calculate the factorial of a number ---
# Review: the first version called itself once per number, so factorial(5000)
# failed with a RecursionError.


def factorial(n: int) -> int:
    """Return the factorial of a non-negative integer.

    Args:
        n: The number to calculate the factorial of.

    Returns:
        The product of all whole numbers from 1 to n, or 1 if n is 0.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    return math.prod(range(1, n + 1))


# --- Example 2: Check if a string is a palindrome ---


def is_palindrome(s: str) -> bool:
    """Check if a string reads the same backwards, ignoring case and spaces.

    Args:
        s: The text to check. Punctuation counts, so "Madam, I'm Adam" is not
            a palindrome here.

    Returns:
        True if the text is a palindrome.
    """
    cleaned = s.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


# --- Example 3: Find the most frequent element in a list ---
# Review: the first version used max(set(items), key=items.count). With a tie the
# answer depended on the order of the set, which for strings changes between runs.
# It also counted the whole list again for every distinct item.


def most_frequent(items: Iterable[Hashable]) -> Any:
    """Find the item that appears most often.

    Args:
        items: The items to count.

    Returns:
        The most frequent item, or None if there are no items. If several items
        are tied, the one that appears first.
    """
    counts = Counter(items).most_common(1)
    return counts[0][0] if counts else None


# --- Example 4: Convert Celsius to Fahrenheit ---


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit.

    Args:
        celsius: The temperature in degrees Celsius.

    Returns:
        The temperature in degrees Fahrenheit.
    """
    return celsius * 9 / 5 + 32


# --- Example 5: Flatten a nested list ---


def flatten(nested: list[Any]) -> list[Any]:
    """Flatten a nested list into a single list.

    Args:
        nested: A list that can contain other lists, at any depth. Tuples and
            other sequences are kept as they are.

    Returns:
        A new list with the items in their original order.
    """
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


if __name__ == "__main__":
    print(factorial(5))  # 120
    print(is_palindrome("racecar"))  # True
    print(most_frequent([1, 2, 2, 3, 3, 3]))  # 3
    print(celsius_to_fahrenheit(100))  # 212.0
    print(flatten([1, [2, [3, 4]], 5]))  # [1, 2, 3, 4, 5]
