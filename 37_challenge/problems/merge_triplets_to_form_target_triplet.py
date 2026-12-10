"""
Merge Triplets to Form Target Triplet (LeetCode 1899)
Pattern: Greedy

You get a list of triplets and a `target` triplet. One operation picks two
different positions and replaces one of the two triplets with the larger value
at each of the three places. You may do this any number of times, including
zero. Decide whether `target` can end up in the list. Return True or False.

Examples:
    triplets = [[2, 1, 1], [1, 3, 4]], target = [2, 3, 4]   ->  True
    triplets = [[2, 1, 5], [1, 3, 1]], target = [2, 3, 4]   ->  False

Constraints:
    1 <= len(triplets) <= 100_000
    each triplet and target have exactly 3 values
    1 <= every value <= 1000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def merge_triplets(triplets: list[list[int]], target: list[int]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: two are enough", solve, True, [[2, 1, 1], [1, 3, 4]], [2, 3, 4])
    check("example: a needed triplet overshoots", solve, False, [[2, 1, 5], [1, 3, 1]], [2, 3, 4])
    check("target already present", solve, True, [[3, 3, 3]], [3, 3, 3])
    check("one triplet that is not the target", solve, False, [[1, 2, 2]], [2, 2, 2])
    check("a matching value inside a triplet that overshoots does not count", solve, False, [[5, 1, 9], [1, 5, 1]], [5, 5, 1])
    check("three different sources", solve, True,
          [[7, 1, 1], [1, 8, 1], [1, 1, 9], [10, 10, 10]], [7, 8, 9])
    check("one value never appears", solve, False, [[1, 2, 2], [2, 1, 2]], [2, 2, 3])
    filler = [[1, 1, 1]] * 99_998
    check_fast("100 000 triplets", solve, True,
               [[1000, 1, 1], *filler, [1, 1000, 1000]], [1000, 1000, 1000])


run_problem(tests, merge_triplets)
