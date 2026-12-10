"""
Time Based Key-Value Store: worked solution

Idea: give each key a list of times and a matching list of values. Times only
grow, so appending keeps the list sorted. For get, bisect_right finds how many
saved times are <= timestamp, and the one just before that point is your value.

Time: O(1) for set, O(log n) for get. Space: O(n).

Usual mistake: using bisect_left, which misses a value saved at exactly that
time. Another one is reading index -1 when nothing is early enough, which
returns the newest value when the answer is "".
"""
from bisect import bisect_right
from collections import defaultdict


class TimeMap:
    def __init__(self) -> None:
        self.times: defaultdict[str, list[int]] = defaultdict(list)
        self.values: defaultdict[str, list[str]] = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append(timestamp)
        self.values[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        i = bisect_right(self.times.get(key, []), timestamp)
        return self.values[key][i - 1] if i else ""
