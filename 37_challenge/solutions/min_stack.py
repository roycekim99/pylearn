"""
Min Stack: worked solution

Idea: store a pair for every value: the value itself and the smallest value in
the stack at the moment you pushed it. Popping removes both together, so the
old minimum comes back on its own.

Time: O(1) per call. Space: O(n).

Usual mistake: keeping a single variable for the minimum. After you pop that
value you no longer know the one before it. Calling min() on the list works
but takes O(n).
"""


class MinStack:
    def __init__(self) -> None:
        self.items: list[tuple[int, int]] = []

    def push(self, val: int) -> None:
        low = min(val, self.items[-1][1]) if self.items else val
        self.items.append((val, low))

    def pop(self) -> None:
        self.items.pop()

    def top(self) -> int:
        return self.items[-1][0]

    def get_min(self) -> int:
        return self.items[-1][1]
