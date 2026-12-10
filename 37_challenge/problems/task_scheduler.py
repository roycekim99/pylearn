"""
Task Scheduler (LeetCode 621)
Pattern: Heap / priority queue

A processor has a list of tasks, each named by a capital letter. Running one
task takes one time slot. Two tasks with the same letter need at least `n` slots
between them. In each slot the processor either runs a task or sits idle, and
you can pick any order for the tasks. Return the smallest number of slots that
finishes all of them.

Examples:
    tasks = ["A","A","A","B","B","B"], n = 2  ->  8   (A B idle A B idle A B)
    tasks = ["A","C","A","B"], n = 1          ->  4   (A B A C)

Constraints:
    1 <= len(tasks) <= 10_000
    tasks[i] is an uppercase English letter
    0 <= n <= 100
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def least_interval(tasks: list[str], n: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(tasks, n):
        return solve(list(tasks), n)

    check("example: idle slots needed", run, 8, "AAABBB", 2)
    check("example: no idle slot needed", run, 4, "ACAB", 1)
    check("n = 0 means no waiting", run, 6, "AAABBB", 0)
    check("one task with the largest n", run, 1, "A", 100)
    check("only one letter", run, 7, "AAA", 2)
    check("more letters than the gap needs", run, 12, "AAABBBCCCDDD", 2)
    check("many other tasks fill every gap", run, 16, "AAAAAABCDEFG", 2)
    check("three letters tie for most common", run, 11, "AAABBBCCCD", 3)
    check("10,000 copies of one letter, n = 100", run, 9999 * 101 + 1, "A" * 10_000, 100)


run_problem(tests, least_interval)
