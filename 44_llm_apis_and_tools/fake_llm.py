"""
A stand-in for `anthropic.Anthropic()`. It has the same call,
client.messages.create(...), and returns objects with the same fields. It does
not think: you give it the replies in order, and it records what you sent.
"""
import copy
from types import SimpleNamespace as Block


def text(words: str):
    return Block(type="text", text=words)


def tool_use(call_id: str, name: str, **arguments):
    return Block(type="tool_use", id=call_id, name=name, input=arguments)


def reply(*blocks, stop_reason=None, input_tokens=20, output_tokens=8):
    if stop_reason is None:
        stop_reason = "tool_use" if any(b.type == "tool_use" for b in blocks) else "end_turn"
    return Block(content=list(blocks), stop_reason=stop_reason,
                 usage=Block(input_tokens=input_tokens, output_tokens=output_tokens))


class FakeClient:
    def __init__(self, *replies) -> None:
        self.replies = list(replies)
        self.requests: list[dict] = []
        self.messages = Block(create=self._create)

    def _create(self, **request):
        self.requests.append(copy.deepcopy(request))
        if not self.replies:
            raise RuntimeError("the fake model has no more replies")
        return self.replies.pop(0)
