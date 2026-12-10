"""
Valid Palindrome (LeetCode 125)
Pattern: Two pointers

You get a string `s`. Keep only its letters and digits and ignore upper or
lower case. Return True if what is left reads the same forwards and backwards.
A string with no letters or digits counts as a palindrome.

Examples:
    s = "No lemon, no melon!"   ->  True
    s = "Python"                ->  False

Constraints:
    1 <= len(s) <= 200_000
    s holds only printable ASCII characters
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def valid_palindrome(s: str) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: sentence with punctuation", solve, True, "A man, a plan, a canal: Panama")
    check("example: not a palindrome", solve, False, "race a car")
    check("only a space", solve, True, " ")
    check("only punctuation", solve, True, ".,!?")
    check("one character", solve, True, "x")
    check("digits are kept: a digit and a letter differ", solve, False, "0P")
    check("digits that differ", solve, False, "1a2")
    check("underscore is not a letter or digit", solve, True, "ab_a")
    check("the mismatch is in the middle", solve, False, "abcdba")
    check_fast("largest input, a palindrome with punctuation", solve, True, "ab, " * 24_999 + "a" + " ,ba" * 24_999)


run_problem(tests, valid_palindrome)
