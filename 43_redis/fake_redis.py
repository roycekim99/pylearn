"""
The few Redis commands the lessons use, kept in a dict. Method names match the
`redis` package (with decode_responses=True). Time comes from a clock you can
move by hand, so expiry can be tested without waiting.
"""
from collections import deque


class Clock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


class FakeRedis:
    def __init__(self, clock=None) -> None:
        self.clock = clock or Clock()
        self.data: dict = {}
        self.expires: dict = {}
        self.commands = 0               # how many commands you have sent

    def _live(self, key):
        self.commands += 1
        if key in self.expires and self.clock() >= self.expires[key]:
            self.data.pop(key, None)
            del self.expires[key]
        return self.data.get(key)

    def set(self, key, value, ex=None, nx=False):
        if self._live(key) is not None and nx:
            return None
        self.data[key] = str(value)
        self.expires.pop(key, None)
        if ex is not None:
            self.expires[key] = self.clock() + ex
        return True

    def get(self, key):
        return self._live(key)

    def delete(self, key):
        found = self._live(key) is not None
        self.data.pop(key, None)
        self.expires.pop(key, None)
        return int(found)

    def incr(self, key):
        value = int(self._live(key) or 0) + 1
        self.data[key] = str(value)
        return value

    def expire(self, key, seconds):
        if self._live(key) is None:
            return False
        self.expires[key] = self.clock() + seconds
        return True

    def ttl(self, key):                  # -2 no key, -1 no expiry
        if self._live(key) is None:
            return -2
        return int(self.expires[key] - self.clock()) if key in self.expires else -1

    def rpush(self, key, *values):
        queue = self._live(key)
        if queue is None:
            queue = self.data[key] = deque()
        queue.extend(str(v) for v in values)
        return len(queue)

    def lpop(self, key):
        queue = self._live(key)
        if not queue:
            return None
        value = queue.popleft()
        if not queue:
            del self.data[key]
        return value

    def llen(self, key):
        return len(self._live(key) or ())
