"""
Valid Palindrome: worked solution

Idea: put one index at each end. Skip anything that is not a letter or
digit, compare the two characters in lower case, then move both inwards.

Time: O(n). Space: O(1).

Usual mistake: using `isalpha()`, which throws away the digits. Use `isalnum()`.
"""


def valid_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True
