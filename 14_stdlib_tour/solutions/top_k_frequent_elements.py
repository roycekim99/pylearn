"""
Top K Frequent Elements: worked solution

Idea: `Counter` counts every value and `most_common(k)` gives the k values
with the highest counts, using a heap inside.

Time: O(n log k). Space: O(n).

Usual mistake: calling `nums.count(x)` for each value. Every call reads the whole
list again.
"""


from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    return [value for value, _ in Counter(nums).most_common(k)]
