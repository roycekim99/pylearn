"""
House Robber II: worked solution

Idea: the first and last house can never both be taken. So solve the straight
row twice, once without the last house and once without the first, and keep the
larger answer.

Time: O(n). Space: O(n) for the two slices.

Usual mistake: forgetting the case with one house. Both slices are empty then, and
you return 0 when the answer is that house.
"""


def rob_circle(nums: list[int]) -> int:
    def rob_row(row: list[int]) -> int:
        two_back, best = 0, 0
        for money in row:
            two_back, best = best, max(best, two_back + money)
        return best

    if len(nums) == 1:
        return nums[0]
    return max(rob_row(nums[1:]), rob_row(nums[:-1]))
