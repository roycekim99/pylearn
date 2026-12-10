"""
Longest Palindromic Substring (LeetCode 5)
Pattern: 1-D dynamic programming

Given a string `s`, return the longest piece of it (characters that sit next to
each other) that reads the same forwards and backwards. If several pieces share
the longest length, any one of them is accepted.

Examples:
    s = "babad"   ->  "bab"    ("aba" is also accepted)
    s = "cbbd"    ->  "bb"

Constraints:
    1 <= len(s) <= 1000
    s contains only English letters and digits
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def longest_palindrome(s: str) -> str:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    def longest(s, length):
        def ok(got):
            return isinstance(got, str) and len(got) == length and got in s and got == got[::-1]
        return ok

    def case(name, s, length):
        check(name, solve, longest(s, length), s)

    case("example: two possible answers of length 3", "babad", 3)
    case("example: even length answer", "cbbd", 2)
    case("one character", "a", 1)
    case("no palindrome longer than 1", "abcde", 1)
    case("the whole string", "racecar", 7)
    case("all the same character", "a" * 200, 200)
    case("a reversed piece elsewhere is not a palindrome", "abacdfgdcaba", 3)
    case("answer at the end, with digits", "xy12321", 5)
    case("upper and lower case differ", "Abba", 2)


run_problem(tests, longest_palindrome)
