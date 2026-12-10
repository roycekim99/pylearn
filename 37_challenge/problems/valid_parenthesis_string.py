"""
Valid Parenthesis String (LeetCode 678)
Pattern: Greedy

You get a string made of `(`, `)` and `*`. Each `*` can stand for `(`, for `)`,
or for nothing. Decide whether some choice makes the brackets balanced: every
`(` has a later `)` and every `)` has an earlier `(`. Return True or False.

Examples:
    s = "(*)"    ->  True
    s = "(**"    ->  True    (one star closes, the other is empty)
    s = ")*("    ->  False

Constraints:
    1 <= len(s) <= 100
    s[i] is "(", ")" or "*"
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def check_valid_string(s: str) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: star can be empty", solve, True, "(*)")
    check("example: star closes", solve, True, "(**")
    check("example: wrong order", solve, False, ")*(")
    check("only a star", solve, True, "*")
    check("one open bracket", solve, False, "(")
    check("a star before cannot close a later open", solve, False, "*(")
    check("closing first, counts alone look fine", solve, False, "())(*")
    check("a star must open", solve, True, "*)")
    check_fast("many stars with no solution", solve, False, "*" * 50 + "(")


run_problem(tests, check_valid_string)
