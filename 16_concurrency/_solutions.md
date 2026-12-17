# Solutions: 16 Concurrency

Try each exercise for 15 minutes before reading on. If a check that uses
timing fails on a busy machine, run it again before you change your code.

## 01_threads_and_locks.py

```python
def ex_run_all(jobs: list) -> None:
    threads = [threading.Thread(target=job) for job in jobs]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


def ex_collect(fn, items: list) -> list:
    results = [None] * len(items)

    def fill(i, item):
        results[i] = fn(item)

    ex_run_all([lambda i=i, item=item: fill(i, item) for i, item in enumerate(items)])
    return results


def ex_counter():
    class Counter:
        def __init__(self):
            self.value = 0
            self._lock = threading.Lock()

        def add(self):
            with self._lock:
                self.value += 1

    return Counter()


def ex_take_both(first, second, action):
    low, high = sorted((first, second), key=id)
    with low, high:
        return action()
```

## 02_queues_and_pools.py

```python
def ex_drain(q) -> list:
    items = []
    while (item := q.get()) is not None:
        items.append(item)
    return items


def ex_pool_map(fn, items: list) -> list:
    with ThreadPoolExecutor(max_workers=3) as pool:
        return list(pool.map(fn, items))


def ex_ok_and_failed(fn, items: list) -> tuple:
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(fn, item) for item in items]
    good = [f.result() for f in futures if f.exception() is None]
    return sorted(good), len(futures) - len(good)


def ex_finish_order(delays: list) -> list:
    with ThreadPoolExecutor(max_workers=len(delays)) as pool:
        futures = {pool.submit(time.sleep, d): d for d in delays}
        return [futures[f] for f in as_completed(futures)]
```

## 03_the_gil.py

```python
def ex_gil_label() -> str:
    probe = getattr(sys, "_is_gil_enabled", None)
    return "GIL on" if probe is None or probe() else "GIL off"


def ex_elapsed(fn) -> tuple:
    start = time.perf_counter()
    result = fn()
    return result, time.perf_counter() - start


def ex_kind_of_work(fn) -> str:
    wall, cpu = time.perf_counter(), time.process_time()
    fn()
    wall, cpu = time.perf_counter() - wall, time.process_time() - cpu
    return "waiting" if cpu < wall / 2 else "computing"


def ex_wait_together(delays: list) -> float:
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=len(delays)) as pool:
        list(pool.map(time.sleep, delays))
    return time.perf_counter() - start
```

## 04_processes.py

```python
def ex_map_in_processes(fn, items: list) -> list:
    with ProcessPoolExecutor(max_workers=2, mp_context=SPAWN) as pool:
        return list(pool.map(fn, items))


def ex_chunks(n: int, parts: int) -> list:
    size, extra = divmod(n, parts)
    ranges, start = [], 0
    for i in range(parts):
        end = start + size + (i < extra)
        ranges.append(range(start, end))
        start = end
    return ranges


def ex_parallel_sum(n: int) -> int:
    return sum(ex_map_in_processes(sum_range, ex_chunks(n, 2)))


def ex_error_name(fn, arg) -> str:
    with ProcessPoolExecutor(max_workers=1, mp_context=SPAWN) as pool:
        error = pool.submit(fn, arg).exception()
    return "ok" if error is None else type(error).__name__
```

## 05_asyncio.py

```python
def ex_run(coro_fn, x):
    return asyncio.run(coro_fn(x))


async def ex_gather_all(fn, items: list) -> list:
    return await asyncio.gather(*(fn(item) for item in items))


async def ex_with_deadline(coro, seconds: float):
    try:
        async with asyncio.timeout(seconds):
            return await coro
    except TimeoutError:
        return None


async def ex_first_done(coros: list):
    tasks = [asyncio.create_task(c) for c in coros]
    done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
    for task in pending:
        task.cancel()
    return done.pop().result()
```

## 06_choosing.py

```python
def ex_pick(computing: bool, jobs: int, async_library: bool) -> str:
    if jobs <= 1:
        return "plain code"
    if computing:
        return "processes"
    return "asyncio" if async_library else "thread pool"


async def ex_limited_gather(fn, items: list, limit: int) -> list:
    gate = asyncio.Semaphore(limit)

    async def one(item):
        async with gate:
            return await fn(item)

    return await asyncio.gather(*(one(item) for item in items))


def ex_limited_threads(fn, items: list, limit: int) -> list:
    with ThreadPoolExecutor(max_workers=limit) as pool:
        return list(pool.map(fn, items))


async def ex_both_worlds(blocking_fn, async_fn, x) -> tuple:
    a, b = await asyncio.gather(asyncio.to_thread(blocking_fn, x), async_fn(x))
    return a, b
```
