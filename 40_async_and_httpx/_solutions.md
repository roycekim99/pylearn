# Solutions

## 01_async_basics.py
```python
async def ex_double_later(n):
    await asyncio.sleep(0.01)
    return n * 2


async def ex_fetch_all(names):
    return await asyncio.gather(*(fetch(n, 0.05) for n in names))
```

## 02_limits_and_timeouts.py
```python
async def ex_map_limited(fn, items, limit):
    seats = asyncio.Semaphore(limit)

    async def one(item):
        async with seats:
            return await fn(item)

    return await asyncio.gather(*(one(i) for i in items))


async def ex_within(coroutine, seconds, default=None):
    try:
        async with asyncio.timeout(seconds):
            return await coroutine
    except TimeoutError:
        return default
```

## 03_httpx.py
```python
def ex_should_retry(status):
    return status in (408, 429) or status >= 500


def ex_headers(key):
    return {"Authorization": f"Bearer {key}", "Accept": "application/json"}


def ex_models(http):
    return http.get("/models").raise_for_status().json()["models"]


async def ex_chat_all(http, prompts):
    async def one(prompt):
        response = await http.post("/chat", json={"prompt": prompt})
        return response.raise_for_status().json()["reply"]

    return await asyncio.gather(*(one(p) for p in prompts))
```
