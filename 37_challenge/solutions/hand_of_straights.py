"""
Hand of Straights: worked solution

Idea: the smallest card left has to start a group. Count the cards, go through the
values in order, and take that many groups out of the next `group_size` values.

Time: O(n log n + n * group_size). Space: O(n).

Usual mistake: removing duplicates with a set, or starting a group from a card that is not
the smallest one left.
"""

from collections import Counter


def is_n_straight_hand(hand: list[int], group_size: int) -> bool:
    if len(hand) % group_size:
        return False
    left = Counter(hand)
    for start in sorted(left):
        groups = left[start]
        if not groups:
            continue
        for card in range(start, start + group_size):
            if left[card] < groups:
                return False
            left[card] -= groups
    return True
