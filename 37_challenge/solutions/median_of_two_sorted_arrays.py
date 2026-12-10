"""
Median of Two Sorted Arrays: worked solution

Idea: cut both lists so that the two left parts together hold half of the
numbers. Binary search the cut in the shorter list. The cut in the other list
follows from it. The cut is right when each left part ends at or below the
start of the other right part. The median comes from the values at the cut.

Time: O(log(min(m, n))). Space: O(1).

Usual mistake: searching the longer list, which can push the other cut out of
range. Another one is forgetting empty sides, handled here with infinities.
"""


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    a, b = sorted((nums1, nums2), key=len)
    total = len(a) + len(b)
    half = (total + 1) // 2
    low, high = 0, len(a)
    while True:
        i = (low + high) // 2
        j = half - i
        a_left = a[i - 1] if i else float("-inf")
        a_right = a[i] if i < len(a) else float("inf")
        b_left = b[j - 1] if j else float("-inf")
        b_right = b[j] if j < len(b) else float("inf")
        if a_left > b_right:
            high = i - 1
        elif b_left > a_right:
            low = i + 1
        elif total % 2:
            return float(max(a_left, b_left))
        else:
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
