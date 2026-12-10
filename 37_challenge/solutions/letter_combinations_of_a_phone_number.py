"""
Letter Combinations of a Phone Number: worked solution

Idea: start with one empty string. For each digit, extend every string you have
with each of that digit's letters.

Time: O(n * 4^n). Space: O(n * 4^n) for the answer.

Usual mistake: returning [""] for an empty input.
"""

KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def letter_combinations(digits: str) -> list[str]:
    if not digits:
        return []
    found = [""]
    for d in digits:
        found = [start + letter for start in found for letter in KEYS[d]]
    return found
