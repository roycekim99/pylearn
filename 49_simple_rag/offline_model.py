"""
A stand-in for `anthropic.Anthropic()` that needs no key and no network. It has
the same call, client.messages.create(...). It does not think: it repeats the
first passage in the prompt and cites it, and it counts how often it was asked.
"""

import re
from types import SimpleNamespace as Block


class OfflineModel:
    def __init__(self) -> None:
        self.requests: list[dict] = []
        self.messages = Block(create=self._create)

    def _create(self, **request):
        self.requests.append(request)
        first = re.search(r"^\[1\] [^:]+: (.*)$", request["messages"][-1]["content"], re.M)
        words = f"{first.group(1)} [1]" if first else "I do not know."
        return Block(content=[Block(type="text", text=words)], stop_reason="end_turn")
