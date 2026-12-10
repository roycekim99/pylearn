"""
Permutation in String (LeetCode 567)
Pattern: Sliding window

You get two strings `s1` and `s2`. Return True if some substring of `s2` (a run
of characters next to each other) uses exactly the letters of `s1`, with the
same counts, in any order. Otherwise return False.

Examples:
    s1 = "tea", s2 = "bigeatery"   ->  True    ("eat" is inside)
    s1 = "ab",  s2 = "acb"         ->  False

Constraints:
    1 <= len(s1), len(s2) <= 10_000
    s1 and s2 contain lowercase English letters only
"""
import random

from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def check_inclusion(s1: str, s2: str) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(s1, s2):
        return solve(s1, s2)

    check("example: found in the middle", run, True, "tea", "bigeatery")
    check("example: letters present but split apart", run, False, "ab", "acb")
    check("s1 longer than s2", run, False, "abcd", "abc")
    check("match at the very start", run, True, "ab", "bacccc")
    check("match at the very end", run, True, "ab", "ccccba")
    check("repeated letters need the same counts", run, False, "aab", "abbb")
    check("same set of letters, wrong counts", run, False, "aabc", "abcc")
    check("one letter each", run, True, "z", "z")
    check("same letter sum, different letters", run, False, "ad", "bc")
    rng = random.Random(567)
    text = "".join(rng.choice("abcdefghij") for _ in range(10_000))
    check_fast("large input with no match", run, False, "a" * 5000, text)


run_problem(tests, check_inclusion)
