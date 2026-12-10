"""
Longest Increasing Subsequence: worked solution

Idea: keep a list where position k holds the smallest value that can end an
increasing result of length k+1. Each new number replaces the first entry that
is not smaller than it, or extends the list. The list stays sorted, so you can
use binary search.

Time: O(n log n). Space: O(n).

Usual mistake: using bisect_right, which lets equal values count as increasing. The
list you keep is also not the subsequence itself, only its length is right.
"""


from bisect import bisect_left


def length_of_lis(nums: list[int]) -> int:
    tails: list[int] = []
    for n in nums:
        i = bisect_left(tails, n)
        if i == len(tails):
            tails.append(n)
        else:
            tails[i] = n
    return len(tails)
