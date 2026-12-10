"""
Letter Combinations of a Phone Number (LeetCode 17)
Pattern: Backtracking

On an old phone keypad each digit from 2 to 9 stands for a few letters:
    2 abc   3 def   4 ghi   5 jkl   6 mno   7 pqrs   8 tuv   9 wxyz
You get a string of such digits. Return every string you can make by picking one
letter for each digit, keeping the digit order. Any order is accepted. For an
empty input return an empty list.

Examples:
    digits = "2"   ->  ["a", "b", "c"]
    digits = "34"  ->  ["dg","dh","di","eg","eh","ei","fg","fh","fi"]

Constraints:
    0 <= len(digits) <= 4
    each digit is between "2" and "9"
"""
from itertools import product

from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def letter_combinations(digits: str) -> list[str]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(digits):
        return sorted(solve(digits))

    def every(*groups):
        return sorted("".join(p) for p in product(*groups))

    check("example: one digit", run, ["a", "b", "c"], "2")
    check("example: two digits", run, every("def", "ghi"), "34")
    check("empty input gives an empty list", run, [], "")
    check("digit with four letters", run, ["p", "q", "r", "s"], "7")
    check("the same digit twice", run, every("abc", "abc"), "22")
    check("last key on the pad", run, every("wxyz", "tuv"), "98")
    check("four digits of four letters", run, every("pqrs", "wxyz", "pqrs", "wxyz"), "7979")


run_problem(tests, letter_combinations)
