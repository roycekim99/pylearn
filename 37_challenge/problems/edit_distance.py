"""
Edit Distance (LeetCode 72)
Pattern: 2-D dynamic programming

You get two words. In one step you may insert one character, delete one
character, or replace one character with another. Return the smallest number of
steps that turns `word1` into `word2`.

Examples:
    word1 = "cat", word2 = "cart"    ->  1    (insert r)
    word1 = "flaw", word2 = "lawn"   ->  2    (delete f, insert n)

Constraints:
    0 <= len(word1), len(word2) <= 500
    both contain only lowercase English letters
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def min_distance(word1: str, word2: str) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: one insert", solve, 1, "cat", "cart")
    check("example: shift by one", solve, 2, "flaw", "lawn")
    check("both empty", solve, 0, "", "")
    check("from empty", solve, 3, "", "abc")
    check("to empty", solve, 3, "abc", "")
    check("same word", solve, 0, "kernel", "kernel")
    check("replace is one step, not two", solve, 3, "abc", "xyz")
    check("classic pair", solve, 3, "kitten", "sitting")
    check_fast("two 40 letter words", solve, 40, "a" * 40, "b" * 40)


run_problem(tests, min_distance)
