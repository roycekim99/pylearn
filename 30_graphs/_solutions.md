# Solutions

```python
def ex_follows(pairs):
    out = defaultdict(list)
    for a, b in pairs:
        out[a].append(b)
    return {name: sorted(who) for name, who in out.items()}


def ex_reachable(links, start):
    seen, stack = {start}, [start]
    while stack:
        for other in links.get(stack.pop(), []):
            if other not in seen:
                seen.add(other)
                stack.append(other)
    return sorted(seen)


def ex_hops(links, start, goal):
    hops, queue = {start: 0}, deque([start])
    while queue:
        here = queue.popleft()
        for other in links.get(here, []):
            if other not in hops:
                hops[other] = hops[here] + 1
                queue.append(other)
    return hops.get(goal, -1)
```
