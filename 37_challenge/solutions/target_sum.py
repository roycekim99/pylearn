"""
Target Sum: worked solution

Idea: keep a dict that maps each running total to the number of ways to get it.
Each new number moves every total up and down.

Time: O(n * total). Space: O(total).

Usual mistake: keeping a set of totals, which loses how many ways reach each one. Another
is treating +0 and -0 as a single choice.
"""

from collections import Counter


def find_target_sum_ways(nums: list[int], target: int) -> int:
    ways = Counter({0: 1})
    for n in nums:
        step = Counter()
        for total, count in ways.items():
            step[total + n] += count
            step[total - n] += count
        ways = step
    return ways[target]
