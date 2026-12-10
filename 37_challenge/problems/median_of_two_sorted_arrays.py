"""
Median of Two Sorted Arrays (LeetCode 4)
Pattern: Binary search

You get two lists, `nums1` and `nums2`, each sorted from small to large. Return
the median of all their numbers taken together: the middle value, or the
average of the two middle values when the total count is even. The goal is
O(log(m + n)) time. These tests are too small to measure that, so check your
own loop.

Examples:
    nums1 = [1, 5], nums2 = [3]      ->  3.0
    nums1 = [1, 9], nums2 = [4, 6]   ->  5.0

Constraints:
    0 <= len(nums1), len(nums2) <= 1000
    1 <= len(nums1) + len(nums2) <= 2000
    -1_000_000 <= nums1[i], nums2[i] <= 1_000_000
"""
import random

from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(a, b):
        return solve(a, b)

    def random_pairs():
        rng = random.Random(4)
        for _ in range(300):
            a = sorted(rng.randint(-5, 5) for _ in range(rng.randint(0, 7)))
            b = sorted(rng.randint(-5, 5) for _ in range(rng.randint(0, 7)))
            if not a and not b:
                continue
            merged = sorted(a + b)
            n = len(merged)
            if solve(a, b) != (merged[(n - 1) // 2] + merged[n // 2]) / 2:
                return (a, b)
        return "all correct"

    check("example: odd total", run, 3, [1, 5], [3])
    check("example: even total", run, 5.0, [1, 9], [4, 6])
    check("even total, lists interleave", run, 2.5, [1, 2], [3, 4])
    check("first list empty", run, 1, [], [1])
    check("second list empty, even count", run, 2.5, [2, 3], [])
    check("all of one list comes before the other", run, 6.5, [7, 8, 9], [1, 2, 6])
    check("very different lengths", run, 5.5, [100], [1, 2, 3, 4, 5, 6, 7, 8, 9])
    check("duplicates across both lists", run, 2, [2, 2, 2], [2, 2])
    check("values at the limits", run, 0, [-1_000_000], [1_000_000])
    check("many small random pairs (shows a failing pair)", random_pairs, "all correct")


run_problem(tests, find_median_sorted_arrays)
