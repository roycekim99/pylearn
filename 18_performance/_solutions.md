# Solutions — 18 Performance

Timing-based checks use generous thresholds; if one fails on a slow
machine, run it again before assuming your code is wrong.

## 01_measuring_first.py

```python
def ex_best_of(fn, repeat: int = 5) -> float:
    best = float("inf")
    for _ in range(repeat):
        t0 = time.perf_counter()
        fn()
        best = min(best, time.perf_counter() - t0)
    return best


def ex_fastest(candidates: dict, number: int = 2000) -> str:
    return min(candidates, key=lambda name: timeit.timeit(candidates[name], number=number))


def ex_fast_lookup(haystack: list):
    members = set(haystack)            # O(n) once
    return lambda x: x in members      # O(1) each


def ex_growth_ratio(fn, small: int, big: int) -> float:
    fn(small)                          # warm up
    t0 = time.perf_counter(); fn(small); t_small = time.perf_counter() - t0
    t0 = time.perf_counter(); fn(big); t_big = time.perf_counter() - t0
    return t_big / t_small
```

## 02_profiling.py

```python
def ex_deep_size(obj) -> int:
    seen = set()

    def walk(o):
        if id(o) in seen:
            return 0
        seen.add(id(o))
        total = sys.getsizeof(o)
        if isinstance(o, dict):
            total += sum(walk(k) + walk(v) for k, v in o.items())
        elif isinstance(o, (list, tuple, set, frozenset)):
            total += sum(walk(x) for x in o)
        return total

    return walk(obj)


def ex_hottest_function(fn) -> str:
    with cProfile.Profile() as prof:
        fn()
    stats = pstats.Stats(prof).stats          # {(file, line, name): (cc, nc, tt, ct, callers)}
    (_, _, name), _ = max(stats.items(), key=lambda kv: kv[1][2])
    return name


def ex_peak_memory(fn) -> int:
    tracemalloc.start()
    try:
        fn()
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
```

## 03_data_structure_choices.py

```python
def ex_recent_lines(maxlen: int):
    class Recent:
        def __init__(self):
            self._d = deque(maxlen=maxlen)
        def add(self, line):
            self._d.append(line)
        def lines(self):
            return list(self._d)
    return Recent()


def ex_top_k(values, k: int) -> list:
    return heapq.nlargest(k, values)


def ex_bucket(breakpoints: list, value) -> int:
    return bisect.bisect_right(breakpoints, value)


def ex_make_slotted_point():
    class Point:
        __slots__ = ("x", "y")
        def __init__(self, x, y):
            self.x, self.y = x, y
    return Point


def ex_fast_dedupe_count(a: list, b: list) -> int:
    return len(set(a) & set(b))
```

## 04_algorithmic_wins.py

```python
def ex_dedupe_keep_order(items: list) -> list:
    return list(dict.fromkeys(items))


def ex_two_sum(nums: list, target: int) -> tuple | None:
    seen = {}                                  # value -> index
    for j, x in enumerate(nums):
        if target - x in seen:
            return (seen[target - x], j)
        seen.setdefault(x, j)
    return None


def ex_range_sum_query(nums: list):
    prefix = list(accumulate(nums, initial=0))
    return lambda i, j: prefix[j] - prefix[i]


@cache
def ex_cached_slow_square(n: int) -> int:
    time.sleep(0.002)
    return n * n
```

## 05_interpreter_level.py

```python
def ex_opnames(fn) -> list[str]:
    return [i.opname for i in dis.get_instructions(fn)]


def ex_folded_constant(expr: str):
    code = compile(expr, "<fold>", "eval")
    if code.co_names:                          # still references a variable
        return None
    consts = [c for c in code.co_consts if c is not None]
    return consts[0] if len(consts) == 1 else None


def ex_hot_loop_sum(n: int) -> int:
    return (n - 1) * n * (2 * n - 1) // 6      # or: sum(i * i for i in range(n))
```

## 06_when_to_leave_pure_python.py

```python
def ex_c_strlen(data: bytes) -> int:
    libc = ctypes.CDLL(ctypes.util.find_library("c"))
    libc.strlen.argtypes = [ctypes.c_char_p]
    libc.strlen.restype = ctypes.c_size_t
    return libc.strlen(data)


def ex_hot_set(profile: dict, threshold: float = 0.8) -> list[str]:
    out, running = [], 0.0
    for name, share in sorted(profile.items(), key=lambda kv: -kv[1]):
        out.append(name)
        running += share
        if running >= threshold:
            break
    return out


def ex_choose_tool(workload: str) -> str:
    table = {"array math": "numpy", "cpu parallel": "multiprocessing",
             "call C library": "ctypes", "many network calls": "asyncio"}
    return table.get(workload, "pure python")
```
