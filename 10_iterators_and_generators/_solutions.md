# Solutions: 10 Iterators and generators

Try each exercise for 15 minutes before reading on. Other answers can be
just as good: if the checks pass and you can explain your code, it counts.

## 01_the_iterator_protocol.py

```python
def ex_first_two(items) -> tuple:
    it = iter(items)
    return next(it, None), next(it, None)


def ex_manual_sum(items) -> int:
    it = iter(items)
    total = 0
    while True:
        try:
            total += next(it)
        except StopIteration:
            return total


def ex_is_iterator(obj) -> bool:
    try:
        return iter(obj) is obj
    except TypeError:                  # not iterable at all
        return False


def ex_evens(limit: int):
    class Evens:
        def __init__(self):
            self.value = 0

        def __iter__(self):
            return self

        def __next__(self):
            if self.value >= limit:
                raise StopIteration
            self.value += 2
            return self.value - 2

    return Evens()
```

## 02_generator_functions.py

```python
def ex_squares(n: int):
    for i in range(n):
        yield i * i


def ex_powers_of_two():
    value = 1
    while True:
        yield value
        value *= 2


def ex_non_comments(lines):
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            yield line


def ex_running_total(numbers):
    total = 0
    for n in numbers:
        total += n
        yield total
```

## 03_lazy_pipelines.py

```python
def ex_total_length(words) -> int:
    return sum(len(w) for w in words)


def ex_first_over(numbers, limit: int):
    return next((n for n in numbers if n > limit), None)


def ex_error_hosts(lines):
    for line in lines:
        host, status, _ = line.split()
        if int(status) >= 500:
            yield host


def ex_numbered(lines):
    stripped = (line.strip() for line in lines)
    for n, line in enumerate((s for s in stripped if s), start=1):
        yield f"{n}: {line}"
```

## 04_itertools.py

```python
def ex_take(n: int, iterable) -> list:
    return list(it.islice(iterable, n))


def ex_biggest_jump(readings: list) -> int:
    return max((b - a for a, b in it.pairwise(readings) if b > a), default=0)


def ex_group_by_ext(files: list) -> dict:
    ext = lambda name: name.rpartition(".")[2]
    ordered = sorted(files, key=lambda name: (ext(name), name))
    return {key: list(group) for key, group in it.groupby(ordered, key=ext)}


def ex_pairs_summing_to(numbers: list, target: int) -> list:
    return [pair for pair in it.combinations(numbers, 2) if sum(pair) == target]
```

## 05_yield_from_and_send.py

```python
def ex_interleave_headers(sections: dict):
    for name, lines in sections.items():
        yield f"# {name}"
        yield from lines


def ex_flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from ex_flatten(item)
        else:
            yield item


def ex_highest_seen():
    highest = None
    while True:
        value = yield highest
        highest = value if highest is None else max(highest, value)


def ex_count_and_report(items):
    count = 0
    for item in items:
        yield item
        count += 1
    return count
```
