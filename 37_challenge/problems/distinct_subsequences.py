"""
Distinct Subsequences (LeetCode 115)
Pattern: 2-D dynamic programming

You get two strings `s` and `t`. A subsequence of `s` is what is left after you
delete any number of characters without reordering the rest. Return how many
different ways you can delete characters from `s` so that exactly `t` is left.
Two ways are different when they keep different positions. The answer fits in a
signed 32-bit integer.

Examples:
    s = "baaa", t = "baa"   ->  3
    s = "abc", t = "abd"    ->  0

Constraints:
    1 <= len(s), len(t) <= 1000
    both contain only English letters
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def num_distinct(s: str, t: str) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: three choices", solve, 3, "baaa", "baa")
    check("example: a letter is missing", solve, 0, "abc", "abd")
    check("same string", solve, 1, "python", "python")
    check("t longer than s", solve, 0, "ab", "abc")
    check("order matters", solve, 0, "ba", "ab")
    check("repeated letters on both sides", solve, 4, "aabb", "ab")
    check("upper and lower case differ", solve, 1, "Aa", "a")
    check_fast("a very large count", solve, 155117520, "a" * 30, "a" * 15)


run_problem(tests, num_distinct)
