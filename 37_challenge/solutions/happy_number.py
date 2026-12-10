"""
Happy Number: worked solution

Idea: remember every value you have seen. Stop at 1, or when a value comes back.

Time: O(log n). Space: O(log n).

Usual mistake: stopping when the number gets down to one digit. 7 is happy.
"""


def is_happy(n: int) -> bool:
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1
