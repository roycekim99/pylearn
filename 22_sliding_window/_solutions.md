# Solutions: 01_sliding_window.py

Try each exercise for 15 minutes first.

```python
def ex_window_averages(values, size):
    total = sum(values[:size])
    out = [total / size]
    for end in range(size, len(values)):
        total += values[end] - values[end - size]
        out.append(total / size)
    return out


def ex_most_online(seen, size):
    count = best = seen[:size].count("1")
    for end in range(size, len(seen)):
        count += (seen[end] == "1") - (seen[end - size] == "1")
        best = max(best, count)
    return best


def ex_shortest_reaching(steps, goal):
    start = total = best = 0
    for end, value in enumerate(steps):
        total += value
        while total >= goal:
            length = end - start + 1
            best = length if best == 0 else min(best, length)
            total -= steps[start]
            start += 1
    return best
```
