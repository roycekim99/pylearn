"""
Multiply Strings (LeetCode 43)
Pattern: Math and geometry

Two non-negative integers are given as strings of digits. Return their product,
also as a string. The point of the exercise is to do the multiplication yourself:
do not turn a whole input string into an `int`.

Examples:
    num1 = "12", num2 = "11"   ->  "132"
    num1 = "305", num2 = "0"   ->  "0"

Constraints:
    1 <= len(num1), len(num2) <= 200
    both contain only digits
    neither has a leading zero, except the number "0" itself
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def multiply(num1: str, num2: str) -> str:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: small numbers", solve, "132", "12", "11")
    check("example: times zero gives one zero", solve, "0", "305", "0")
    check("zero times zero", solve, "0", "0", "0")
    check("single digits with carry", solve, "81", "9", "9")
    check("zeros inside the result", solve, "10201", "101", "101")
    check("different lengths", solve, "999999999000", "999999999", "1000")
    check("far beyond 64 bits", solve, "121932631137021795226185032733622923332237463801111263526900",
          "123456789012345678901234567890", "987654321098765432109876543210")
    check("200 digits each", solve, "9" * 199 + "8" + "0" * 199 + "1", "9" * 200, "9" * 200)


run_problem(tests, multiply)
