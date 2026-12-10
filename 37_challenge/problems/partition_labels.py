"""
Partition Labels (LeetCode 763)
Pattern: Greedy

You get a string. Cut it into as many pieces as possible so that each letter
appears in only one piece. The pieces joined in order must give the original
string back. Return the length of each piece, in order.

Examples:
    s = "abacdc"   ->  [3, 3]        ("aba", "cdc")
    s = "xyz"      ->  [1, 1, 1]

Constraints:
    1 <= len(s) <= 500
    s contains only lowercase English letters
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def partition_labels(s: str) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: two pieces", solve, [3, 3], "abacdc")
    check("example: all different", solve, [1, 1, 1], "xyz")
    check("one letter", solve, [1], "q")
    check("same letter repeated", solve, [5], "aaaaa")
    check("first letter returns at the end", solve, [5], "abcda")
    check("a later letter stretches the piece", solve, [6, 1], "abacbcd")
    check("longest input", solve, [250, 250], "a" * 250 + "b" * 250)


run_problem(tests, partition_labels)
