"""
Palindrome Partitioning (LeetCode 131)
Pattern: Backtracking

Cut a string into pieces so that every piece is a palindrome (it reads the same
in both directions). Return every way of doing that, each as the list of pieces
from left to right. The ways can be returned in any order.

Examples:
    s = "aab"  ->  [["a","a","b"], ["aa","b"]]
    s = "z"    ->  [["z"]]

Constraints:
    1 <= len(s) <= 16
    s holds lowercase English letters only
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def partition(s: str) -> list[list[str]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(s):
        return sorted(list(p) for p in solve(s))

    check("example: two ways", run, [["a", "a", "b"], ["aa", "b"]], "aab")
    check("one letter", run, [["z"]], "z")
    check("no longer palindrome", run, [["a", "b", "c"]], "abc")
    check("odd length palindrome", run, [["a", "b", "a"], ["aba"]], "aba")
    check("even length palindrome", run,
          [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]], "abba")
    check("overlapping palindromes", run,
          [["a", "a", "a"], ["a", "aa"], ["aa", "a"], ["aaa"]], "aaa")

    def sixteen(result):
        return (len(result) == 2 ** 15 and len({tuple(p) for p in result}) == 2 ** 15
                and all("".join(p) == "a" * 16 for p in result))

    check("sixteen equal letters", run, sixteen, "a" * 16)


run_problem(tests, partition)
