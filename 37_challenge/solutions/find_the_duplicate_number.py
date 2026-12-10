"""
Find the Duplicate Number: worked solution

Idea: read nums as a linked list where index i points to index nums[i]. Two
indices point to the repeated value, so the walk from index 0 enters a cycle at
that value. Run a slow and a fast pointer until they meet. Then start a second
slow pointer at 0 and move both one step at a time. They meet at the start of
the cycle.

Time: O(n). Space: O(1).

Usual mistake: using sum(nums) minus the sum of 1 to n, which only works when
the value appears exactly twice. Another one is returning the first meeting
point, which is somewhere in the cycle but not always its start.
"""


def find_duplicate(nums: list[int]) -> int:
    slow = fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    other = 0
    while other != slow:
        slow = nums[slow]
        other = nums[other]
    return slow
