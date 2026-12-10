"""
Jump Game II: worked solution

Idea: think in rounds. All positions you can reach with k jumps form one block.
While scanning a block, note the farthest index any of its positions reaches.
That is where the next block ends.

Time: O(n). Space: O(1).

Usual mistake: always jumping as far as possible, or to the biggest number in reach. What
counts is the index plus its value.
"""


def jump(nums: list[int]) -> int:
    jumps = block_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == block_end:
            jumps += 1
            block_end = farthest
    return jumps
