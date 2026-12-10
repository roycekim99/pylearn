"""
Evaluate Reverse Polish Notation (LeetCode 150)
Pattern: Stack

You get a list of strings `tokens` that writes a calculation with each operator
after its two operands. For example ["2", "3", "+"] means 2 + 3. The operators
are "+", "-", "*" and "/". Division drops the fraction, so the result moves
toward zero. Return the value of the whole expression.

Examples:
    ["2", "3", "+", "4", "*"]    ->  20     ((2 + 3) * 4)
    ["10", "6", "2", "/", "-"]   ->  7      (10 - 6 / 2)

Constraints:
    1 <= len(tokens) <= 10_000
    each token is an operator or an integer from -200 to 200
    the expression is always valid and never divides by zero
    every value along the way fits in a 32-bit integer
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def eval_rpn(tokens: list[str]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(text):
        return solve(text.split())

    check("example: add then multiply", run, 20, "2 3 + 4 *")
    check("example: divide then subtract", run, 7, "10 6 2 / -")
    check("a single number", run, -42, "-42")
    check("subtraction keeps the operand order", run, -5, "4 9 -")
    check("negative division moves toward zero", run, -3, "-7 2 /")
    check("dividing by a negative also moves toward zero", run, -3, "7 -2 /")
    check("small negative fraction becomes 0", run, 0, "6 -132 /")
    check("two negatives", run, 3, "-7 -2 /")
    check("longer expression", run, 22, "10 6 9 3 + -11 * / * 17 + 5 +")
    check("long chain of additions", run, 5000, "1" + " 1 +" * 4999)


run_problem(tests, eval_rpn)
