"""
Daily Temperatures: worked solution

Idea: keep a stack of days that are still waiting for a warmer one. Their
temperatures never rise from bottom to top. When today is warmer than the day
on top, that day has its answer, so pop it and write down the gap.

Time: O(n), because each day is pushed and popped at most once. Space: O(n).

Usual mistake: scanning forward from every day, which is O(n^2). Another one is
popping on equal temperatures, but equal is not warmer.
"""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    wait = [0] * len(temperatures)
    waiting: list[int] = []
    for day, temp in enumerate(temperatures):
        while waiting and temperatures[waiting[-1]] < temp:
            earlier = waiting.pop()
            wait[earlier] = day - earlier
        waiting.append(day)
    return wait
