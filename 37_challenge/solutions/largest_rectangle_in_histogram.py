"""
Largest Rectangle in Histogram: worked solution

Idea: keep a stack of (start, height) with rising heights. When a lower bar
arrives, every taller bar on the stack has to end here, so measure it and pop
it. The new bar can reach back to where the last popped one started. A final
bar of height 0 empties the stack.

Time: O(n). Space: O(n).

Usual mistake: forgetting the bars still on the stack at the end, or giving the
new bar its own position as the start.
"""


def largest_rectangle_area(heights: list[int]) -> int:
    best = 0
    stack: list[tuple[int, int]] = []
    for i, height in enumerate([*heights, 0]):
        start = i
        while stack and stack[-1][1] >= height:
            start, taller = stack.pop()
            best = max(best, taller * (i - start))
        stack.append((start, height))
    return best
