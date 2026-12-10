# Solutions: 34_intervals

Try for 15 minutes before you read these.

## 01_ranges_and_sorting.py

```python
def ex_overlap_hours(a: tuple, b: tuple) -> int:
    return max(0, min(a[1], b[1]) - max(a[0], b[0]))

def ex_busy_at(bookings: list, hour: int) -> int:
    return sum(start <= hour < end for start, end in bookings)

def ex_free_gaps(bookings: list, opens: int, closes: int) -> list:
    gaps, free_from = [], opens
    for start, end in sorted(bookings):
        if start > free_from:
            gaps.append((free_from, start))
        free_from = end
    if free_from < closes:
        gaps.append((free_from, closes))
    return gaps
```
