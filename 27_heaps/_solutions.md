# Solutions

```python
def ex_fastest(times, k):
    heap = list(times)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(k)]


def ex_serve_order(jobs):
    heap = [(priority, i, name) for i, (priority, name) in enumerate(jobs)]
    heapq.heapify(heap)
    return [heapq.heappop(heap)[2] for _ in range(len(heap))]


def ex_join_cables(lengths):
    heap = list(lengths)
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        joined = heapq.heappop(heap) + heapq.heappop(heap)
        total += joined
        heapq.heappush(heap, joined)
    return total
```
