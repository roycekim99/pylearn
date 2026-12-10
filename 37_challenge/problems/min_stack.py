"""
Min Stack (LeetCode 155)
Pattern: Stack

Build a stack class that can also report its smallest value. It needs:
    push(val)    put val on top
    pop()        remove the top value
    top()        return the top value
    get_min()    return the smallest value currently in the stack
Each method should take constant time.

Example:
    push(5), push(2), push(8)
    get_min()  ->  2
    pop(), pop()
    get_min()  ->  5
    top()      ->  5

Constraints:
    -2**31 <= val <= 2**31 - 1
    pop, top and get_min are only called on a stack that is not empty
    at most 30_000 calls in total
"""
from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class MinStack:
    def __init__(self) -> None:
        todo()

    def push(self, val: int) -> None:
        todo()

    def pop(self) -> None:
        todo()

    def top(self) -> int:
        todo()

    def get_min(self) -> int:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(*calls):
        results = drive(solve, (), list(calls))
        return [r for (name, *_), r in zip(calls, results) if name in ("top", "get_min")]

    push = lambda v: ("push", v)
    pop, top, low = ("pop",), ("top",), ("get_min",)

    check("example: minimum returns after pops", run, [2, 5, 5],
          push(5), push(2), push(8), low, pop, pop, low, top)
    check("one value", run, [7, 7], push(7), top, low)
    check("the minimum is pushed twice and popped once", run, [1, 1, 3],
          push(3), push(1), push(1), low, pop, low, pop, low)
    check("minimum changes on every push", run, [4, 3, 2, 3, 4],
          push(4), low, push(3), low, push(2), low, pop, low, pop, low)
    check("negative values and both limits", run, [-2**31, -2**31, 2**31 - 1],
          push(2**31 - 1), push(-2**31), low, top, pop, low)
    check("empty the stack and start again", run, [1, 9, 9],
          push(1), low, pop, push(9), low, top)

    def many():
        calls = [push(-i) for i in range(15_000)] + [low] * 15_000
        return drive(solve, (), calls)[15_000:] == [-14_999] * 15_000

    check_fast("30_000 calls on a deep stack", many, True)


run_problem(tests, MinStack)
