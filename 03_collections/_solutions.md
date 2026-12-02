# Solutions — 03 Collections

Try each exercise for 15 minutes before reading. These are *one* correct
answer each, not the only one.

## 01_lists.py

```python
def ex_middle(items):
    n = len(items)
    if n == 0:
        return []
    mid = n // 2
    return [items[mid]] if n % 2 else items[mid - 1:mid + 1]

def ex_rotate_left(items, k):
    if not items:
        return []
    k %= len(items)
    return items[k:] + items[:k]      # slices build new lists; input untouched

def ex_sort_by_len_then_alpha(words):
    return sorted(words, key=lambda w: (len(w), w))

def ex_make_grid(rows, cols):
    return [[0] * cols for _ in range(rows)]   # NOT [[0] * cols] * rows
```

## 02_tuples_and_unpacking.py

```python
def ex_min_max(nums):
    return min(nums), max(nums)

def ex_first_and_rest(items):
    first, *rest = items
    return first, rest

def ex_swap_pairs(pairs):
    return [(b, a) for a, b in pairs]

def ex_index_by_coord(cells):
    return {(x, y): label for x, y, label in cells}

def ex_column_sums(rows):
    return tuple(sum(col) for col in zip(*rows))
```

## 03_dicts.py

```python
def ex_invert(d):
    return {v: k for k, v in d.items()}

def ex_word_count(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts

def ex_group_by_first_letter(words):
    groups = {}
    for w in words:
        groups.setdefault(w[0], []).append(w)
    return groups

def ex_deep_get(d, path, default=None):
    node = d
    for key in path:
        if not isinstance(node, dict) or key not in node:
            return default
        node = node[key]
    return node
```

## 04_sets.py

```python
def ex_common(a, b):
    return sorted(set(a) & set(b))

def ex_missing_from(expected, present):
    return set(expected) - set(present)

def ex_has_duplicates(items):
    return len(set(items)) != len(items)

def ex_count_unordered_pairs(pairs):
    return len({frozenset(p) for p in pairs})   # frozenset({'a'}) covers ('a','a')

def ex_first_seen_dupe(items):
    seen = set()
    for x in items:
        if x in seen:
            return x
        seen.add(x)
    return None
```

## 05_comprehensions.py

```python
def ex_squares_of_evens(nums):
    return [n * n for n in nums if n % 2 == 0]

def ex_name_lengths(names):
    return {n.lower(): len(n) for n in names}

def ex_flatten(grid):
    return [cell for row in grid for cell in row]

def ex_initials(names):
    return {n[0].upper() for n in names if n}

def ex_pairs_summing_to(nums, target):
    return {(a, b) if a < b else (b, a)
            for i, a in enumerate(nums)
            for j, b in enumerate(nums)
            if i < j and a != b and a + b == target}
    # a != b keeps the tuple strictly a < b, as the spec requires
```

## 06_slicing_deep_dive.py

```python
def ex_every_other(items):
    return items[::2]

def ex_last_n(items, n):
    return items[len(items) - n:] if n else []     # items[-0:] would be everything
    # alternative: items[-n:] if n else []

def ex_chunk(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]

def ex_replace_range(items, start, stop, new):
    return items[:start] + list(new) + items[stop:]

DATE, TIME, HOST, STATUS = slice(0, 10), slice(11, 16), slice(17, 24), slice(24, 28)

def ex_parse_fixed(line):
    return {
        "date": line[DATE],
        "time": line[TIME],
        "host": line[HOST].strip(),
        "status": line[STATUS].strip(),
    }
```
