"""
Valid Parentheses (LeetCode 20)
Pattern: Stack

You get a string `s` made only of the brackets ()[]{}. Return True if it is
well formed: every opening bracket is closed by the same kind, in the right
order, and no closing bracket appears without its opening one.

Examples:
    s = "{[]()}"   ->  True
    s = "([)]"     ->  False

Constraints:
    1 <= len(s) <= 10_000
    s holds only the characters ()[]{}
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_valid(s: str) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: one pair", solve, True, "()")
    check("example: three pairs in a row", solve, True, "()[]{}")
    check("example: wrong kind closes", solve, False, "(]")
    check("nested pairs", solve, True, "{[()()]}")
    check("crossed pairs with matching counts", solve, False, "([)]")
    check("one opening bracket", solve, False, "(")
    check("one closing bracket", solve, False, "]")
    check("closes before it opens", solve, False, ")(")
    check("something left open at the end", solve, False, "()((")
    check("an extra closer at the end", solve, False, "()}")
    check("deepest nesting", solve, True, "(" * 5000 + ")" * 5000)


run_problem(tests, is_valid)
