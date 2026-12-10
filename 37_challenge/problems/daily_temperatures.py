"""
Daily Temperatures (LeetCode 739)
Pattern: Stack

You get a list `temperatures` with one reading per day. Return a list of the
same length where position i holds the number of days you wait after day i
until a strictly warmer day. Put 0 if no warmer day comes.

Examples:
    [60, 62, 61, 70]   ->  [1, 2, 1, 0]
    [80, 70, 60]       ->  [0, 0, 0]

Constraints:
    1 <= len(temperatures) <= 100_000
    30 <= temperatures[i] <= 100
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def daily_temperatures(temperatures: list[int]) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(temperatures):
        return list(solve(temperatures))

    check("example: mixed days", run, [1, 2, 1, 0], [60, 62, 61, 70])
    check("example: only cooling", run, [0, 0, 0], [80, 70, 60])
    check("one day", run, [0], [55])
    check("an equal temperature is not warmer", run, [2, 1, 0], [50, 50, 51])
    check("all the same", run, [0, 0, 0, 0], [40, 40, 40, 40])
    check("long waits and short waits", run, [1, 1, 4, 2, 1, 1, 0, 0],
          [73, 74, 75, 71, 69, 72, 76, 73])
    check("lowest and highest readings", run, [1, 0, 0], [30, 100, 30])
    big = [50] * 99_999 + [90]
    check_fast("largest input, warm day at the very end", run,
               list(range(99_999, -1, -1)), big)


run_problem(tests, daily_temperatures)
