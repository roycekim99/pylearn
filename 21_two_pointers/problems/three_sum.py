"""
Three Sum (LeetCode 15)
Pattern: Two pointers

You get a list of integers `nums`. Find every group of three numbers, taken
from three different positions, that adds up to 0. Return them as a list of
triplets. Each set of three values appears only once, even if it can be picked
from several positions. The order of the triplets and inside them is free.

Examples:
    nums = [-4, 1, 3, 2, 0]   ->  [[-4, 1, 3]]
    nums = [1, 2, 3]          ->  []

Constraints:
    3 <= len(nums) <= 3_000
    -100_000 <= nums[i] <= 100_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def three_sum(nums: list[int]) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def triplets(nums):
        return sorted(sorted(t) for t in solve(list(nums)))

    check("example: two triplets", triplets, [[-1, -1, 2], [-1, 0, 1]], [-1, 0, 1, 2, -1, -4])
    check("example: no triplet", triplets, [], [0, 1, 1])
    check("example: all zeros", triplets, [[0, 0, 0]], [0, 0, 0])
    check("many zeros give one triplet", triplets, [[0, 0, 0]], [0, 0, 0, 0, 0])
    check("one element cannot be used twice", triplets, [], [-4, 2, 5])
    check("repeated values give no repeated triplet", triplets, [[-2, 0, 2]],
          [-2, 0, 0, 2, 2, -2])
    check("two equal values inside one triplet", triplets, [[-4, 2, 2], [-2, 0, 2]],
          [-4, -2, 2, 2, 0])
    check("several pairs for the same first value", triplets,
          [[-5, 0, 5], [-5, 1, 4], [-5, 2, 3]], [3, -5, 0, 4, 1, 5, 2])
    check("only positive numbers", triplets, [], [1, 2, 3, 4])
    big = list(range(-40, 0)) + list(range(90_000, 91_500)) + [-100_000, 50_000, 50_000]
    check_fast("a large input", triplets, [[-100_000, 50_000, 50_000]], big)


run_problem(tests, three_sum)
