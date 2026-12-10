# Solutions: 31_dynamic_programming_1d

Try for 15 minutes before you read these.

## 01_memo_and_tables.py

```python
def ex_collatz_length(n: int) -> int:
    length = 1
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        length += 1
    return length

def ex_min_steps_to_one(n: int) -> int:
    steps = [0] * (n + 1)
    for i in range(2, n + 1):
        options = [steps[i - 1]]
        if i % 2 == 0:
            options.append(steps[i // 2])
        if i % 3 == 0:
            options.append(steps[i // 3])
        steps[i] = 1 + min(options)
    return steps[n]

def ex_longest_rising_run(readings: list) -> int:
    best = run = 0
    previous = None
    for value in readings:
        run = run + 1 if previous is not None and value > previous else 1
        best = max(best, run)
        previous = value
    return best
```
