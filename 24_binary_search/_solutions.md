# Solutions: 01_binary_search.py

Try each exercise for 15 minutes first.

```python
from bisect import bisect_left, bisect_right


def ex_count_between(sorted_values, low, high):
    return bisect_right(sorted_values, high) - bisect_left(sorted_values, low)


def ex_first_bad_build(builds, is_bad):
    lo, hi = 1, builds
    while lo < hi:
        mid = (lo + hi) // 2
        if is_bad(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def ex_integer_sqrt(n):
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo
```
