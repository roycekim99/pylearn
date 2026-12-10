"""
Course Schedule (LeetCode 207)
Pattern: Graphs

There are `num_courses` courses, numbered from 0. A pair [a, b] in
`prerequisites` means you must finish course b before you can take course a.
Return True if there is some order in which you can finish every course.

Examples:
    num_courses = 2, prerequisites = [[1, 0]]           ->  True
    num_courses = 2, prerequisites = [[1, 0], [0, 1]]   ->  False

Constraints:
    1 <= num_courses <= 2_000
    0 <= len(prerequisites) <= 5_000
    0 <= a, b < num_courses
    all pairs are different
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: one prerequisite", solve, True, 2, [[1, 0]])
    check("example: two courses need each other", solve, False, 2, [[1, 0], [0, 1]])
    check("no prerequisites", solve, True, 3, [])
    check("a course that needs itself", solve, False, 1, [[0, 0]])
    check("two routes to the same course is not a loop", solve, True,
          4, [[1, 0], [2, 0], [3, 1], [3, 2]])
    check("a loop away from course 0", solve, False, 5, [[1, 0], [2, 3], [3, 4], [4, 2]])
    check("a later course leads into checked ones", solve, True, 3, [[0, 1], [2, 0], [2, 1]])
    check("the longest chain (deep recursion breaks here)", solve, True,
          2000, [[i, i + 1] for i in range(1999)])
    check("one huge loop", solve, False, 2000, [[i, (i + 1) % 2000] for i in range(2000)])

    ladder = [[a, b] for i in range(0, 198, 2) for a in (i, i + 1) for b in (i + 2, i + 3)]
    check_fast("many routes through the same courses", solve, True, 200, ladder)


run_problem(tests, can_finish)
