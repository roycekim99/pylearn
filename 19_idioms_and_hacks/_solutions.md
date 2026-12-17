# Solutions: 19 Idioms and hacks

Try each exercise for 15 minutes before reading on.

## 01_missing_values.py

```python
def ex_page_size(size=None) -> int:
    return 50 if size is None else size


def ex_first_not_none(*values):
    return next((v for v in values if v is not None), None)


def ex_longest(words: list) -> str:
    return max(words, key=len, default="")


def ex_lookup(d: dict, key, *default):
    if key in d or not default:
        return d[key]
    return default[0]
```

## 02_sorting_and_picking.py

```python
def ex_ranking(scores: dict) -> list:
    return sorted(scores, key=lambda name: (-scores[name], name))


def ex_none_last(values: list) -> list:
    return sorted(values, key=lambda v: (v is None, v or 0))


def ex_all_longest(words: list) -> list:
    top = max(map(len, words), default=0)
    return [w for w in words if len(w) == top]


def ex_version_sort(versions: list) -> list:
    return sorted(versions, key=lambda v: [int(p) for p in v.split(".")])
```

## 03_dict_tricks.py

```python
def ex_squares_cache():
    class Squares(dict):
        def __missing__(self, n):
            self[n] = n * n
            return self[n]

    return Squares()


def ex_diff(old: dict, new: dict) -> tuple:
    added = sorted(new.keys() - old.keys())
    removed = sorted(old.keys() - new.keys())
    changed = sorted(k for k in old.keys() & new.keys() if old[k] != new[k])
    return added, removed, changed


def ex_invert(d: dict) -> dict:
    result = {}
    for key, value in d.items():
        result.setdefault(value, []).append(key)
    return result


def ex_count_tree(paths: list) -> dict:
    root = {}
    for path in paths:
        node = root
        for part in path.split("/"):
            node = node.setdefault(part, {})
    return root
```

## 04_sequence_tricks.py

```python
def ex_read_until(fn, stop) -> list:
    return list(iter(fn, stop))


def ex_rotate_right(items: list, k: int) -> list:
    if not items:
        return []
    k %= len(items)
    return items[len(items) - k:] + items[:len(items) - k]


def ex_turn_clockwise(grid: list) -> list:
    return [list(column) for column in zip(*grid[::-1])]


def ex_remove_in_place(items: list, bad) -> list:
    items[:] = [x for x in items if x != bad]
    return items
```

## 05_debugging_shortcuts.py

```python
def ex_thousands(n: int) -> str:
    return f"{n:,}"


def ex_bits(n: int) -> str:
    return f"{n:08b}"


def ex_preview(value) -> str:
    return reprlib.repr(value)


def ex_require_positive(n: int) -> int:
    if n <= 0:
        raise ValueError(f"expected a positive number, got {n}")
    return n
```
