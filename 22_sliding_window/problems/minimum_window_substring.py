"""
Minimum Window Substring (LeetCode 76)
Pattern: Sliding window

You get two strings `s` and `t`. Return the shortest piece of `s` that contains
every character of `t`, counting repeats: if t has two "a", the piece needs at
least two. Return "" if no piece does. The tests only use inputs with one
shortest answer.

Examples:
    s = "xxbyaxab", t = "ab"   ->  "ab"
    s = "hello", t = "z"       ->  ""

Constraints:
    1 <= len(s), len(t) <= 100_000
    s and t hold uppercase and lowercase English letters
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def min_window(s: str, t: str) -> str:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: window in the middle and end", solve, "BANC", "ADOBECODEBANC", "ABC")
    check("example: the whole string", solve, "a", "a", "a")
    check("example: not enough copies", solve, "", "a", "aa")
    check("repeats in t must all be covered", solve, "aca", "abxxaca", "aa")
    check("t longer than s", solve, "", "ab", "abc")
    check("upper and lower case differ", solve, "", "abc", "A")
    check("the answer is at the very start", solve, "ba", "baxxxxb", "ab")
    check("extra copies inside the window are fine", solve, "baaac", "xxbaaacxx", "bc")
    big = "a" * 59_999 + "b"
    check_fast("a long input", solve, "ab", big, "ab")


run_problem(tests, min_window)
