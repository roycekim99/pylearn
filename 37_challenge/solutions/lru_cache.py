"""
LRU Cache: worked solution

Idea: you need lookup by key and an order by last use. OrderedDict is a dict
joined to a doubly linked list, so it gives both. Move a key to the end when
you use it, and remove from the front when you are over capacity. In an
interview you may be asked to build the linked list yourself.

Time: O(1) per call. Space: O(capacity).

Usual mistake: forgetting that put on a key that already exists must refresh
it. Keeping the order in a plain list makes each call O(capacity).
"""
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.items: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.items:
            return -1
        self.items.move_to_end(key)
        return self.items[key]

    def put(self, key: int, value: int) -> None:
        self.items[key] = value
        self.items.move_to_end(key)
        if len(self.items) > self.capacity:
            self.items.popitem(last=False)
