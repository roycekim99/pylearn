# Solutions: 01_two_pointers.py

Try each exercise for 15 minutes first.

```python
def ex_keep_positive(numbers):
    write = 0
    for value in numbers:
        if value > 0:
            numbers[write] = value
            write += 1
    return write


def ex_squares_sorted(numbers):
    left, right = 0, len(numbers) - 1
    out = [0] * len(numbers)
    for slot in range(len(numbers) - 1, -1, -1):
        if abs(numbers[left]) > abs(numbers[right]):
            out[slot] = numbers[left] ** 2
            left += 1
        else:
            out[slot] = numbers[right] ** 2
            right -= 1
    return out


def ex_closest_gap(a, b):
    i = j = 0
    best = abs(a[0] - b[0])
    while i < len(a) and j < len(b):
        best = min(best, abs(a[i] - b[j]))
        if a[i] < b[j]:
            i += 1
        else:
            j += 1
    return best
```
