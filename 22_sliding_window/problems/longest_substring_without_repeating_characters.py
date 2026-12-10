"""
Longest Substring Without Repeating Characters (LeetCode 3)
Pattern: Sliding window

You get a string `s`. Return the length of the longest piece of it, with the
characters next to each other, in which no character appears twice.

Examples:
    s = "pythonpath"   ->  7     ("ythonpa")
    s = "zzz"          ->  1

Constraints:
    0 <= len(s) <= 50_000
    s holds English letters, digits, symbols and spaces
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def length_of_longest_substring(s: str) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: repeating block", solve, 3, "abcabcbb")
    check("example: one letter repeated", solve, 1, "bbbbb")
    check("example: the answer is a substring, not a subsequence", solve, 3, "pwwkew")
    check("empty string", solve, 0, "")
    check("a single space", solve, 1, " ")
    check("no repeats at all", solve, 6, "a1 !B?")
    check("upper and lower case differ", solve, 2, "aAaA")
    check("a repeat from before the window is ignored", solve, 3, "abbac")
    check("the window restarts just after the old copy", solve, 3, "dvdf")
    big = "".join(map(chr, range(32, 127))) * 526
    check_fast("a long input", solve, 95, big[:50_000])


run_problem(tests, length_of_longest_substring)
