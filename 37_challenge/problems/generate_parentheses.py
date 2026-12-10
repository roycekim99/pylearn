"""
Generate Parentheses (LeetCode 22)
Pattern: Stack

You get an integer `n`. Return every string made of n opening and n closing
round brackets where the brackets match up correctly. Each string appears once,
and the list can be in any order.

Examples:
    n = 1   ->  ["()"]
    n = 2   ->  ["(())", "()()"]

Constraints:
    1 <= n <= 8
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def generate_parenthesis(n: int) -> list[str]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(n):
        return sorted(solve(n))

    def valid(text, n):
        depth = 0
        for ch in text:
            depth += {"(": 1, ")": -1}[ch]
            if depth < 0:
                return False
        return depth == 0 and len(text) == 2 * n

    def all_good(n, count):
        out = solve(n)
        return len(out) == count and len(set(out)) == count and all(valid(s, n) for s in out)

    check("example: n = 1", run, ["()"], 1)
    check("example: n = 2", run, ["(())", "()()"], 2)
    check("n = 3 gives all five", run,
          ["((()))", "(()())", "(())()", "()(())", "()()()"], 3)
    check("n = 4: 14 valid and different strings", all_good, True, 4, 14)
    check("n = 5: 42 valid and different strings", all_good, True, 5, 42)
    check("largest n = 8: 1430 valid and different strings", all_good, True, 8, 1430)


run_problem(tests, generate_parenthesis)
