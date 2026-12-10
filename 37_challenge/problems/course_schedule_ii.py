"""
Course Schedule II (LeetCode 210)
Pattern: Graphs

There are `num_courses` courses numbered from 0. Each pair [a, b] in
`prerequisites` means you must finish course b before you can start course a.
Return one order in which you can take every course. If there is no such order,
return an empty list. When several orders work, any one is accepted.

Examples:
    num_courses = 2, prerequisites = [[1, 0]]          ->  [0, 1]
    num_courses = 2, prerequisites = [[1, 0], [0, 1]]  ->  []

Constraints:
    1 <= num_courses <= 2000
    0 <= len(prerequisites) <= num_courses * (num_courses - 1)
    0 <= a, b < num_courses, a != b, and every pair is different
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(n, pairs):
        return solve(n, [list(p) for p in pairs])

    def valid(n, pairs):
        def ok(order):
            at = {course: i for i, course in enumerate(order)}
            return (len(order) == n and set(at) == set(range(n))
                    and all(at[b] < at[a] for a, b in pairs))
        return ok

    diamond = [[1, 0], [2, 0], [3, 1], [3, 2]]
    forest = [[1, 0], [3, 2]]
    check("example: two courses", run, [0, 1], 2, [[1, 0]])
    check("example: two courses that need each other", run, [], 2, [[1, 0], [0, 1]])
    check("one course", run, [0], 1, [])
    check("no prerequisites includes every course", run, valid(4, []), 4, [])
    check("two paths to the same course", run, valid(4, diamond), 4, diamond)
    check("separate groups and a lone course", run, valid(5, forest), 5, forest)
    check("a cycle in only one part", run, [], 4, [[1, 0], [2, 3], [3, 2]])
    check("a longer cycle", run, [], 3, [[0, 1], [1, 2], [2, 0]])
    dense = [[a, b] for a in range(500) for b in range(a)]
    check_fast("500 courses that each need all earlier ones", run, list(range(500)), 500, dense)


run_problem(tests, find_order)
