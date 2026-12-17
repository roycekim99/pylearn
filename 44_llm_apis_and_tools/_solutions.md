# Solutions

## 01_messages.py
```python
def ex_ask(client, question):
    answer = client.messages.create(model=MODEL, max_tokens=300,
                                    messages=[{"role": "user", "content": question}])
    return "".join(b.text for b in answer.content if b.type == "text")


def ex_cost(usage, input_price, output_price):
    return (usage.input_tokens * input_price + usage.output_tokens * output_price) / 1_000_000


def ex_trim(history, keep):
    kept = history[-keep:]
    while kept and kept[0]["role"] != "user":
        kept = kept[1:]
    return kept
```

## 02_tool_use.py
```python
def ex_tool_spec():
    return {"name": "add", "description": "Add two numbers.",
            "input_schema": {"type": "object",
                             "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                             "required": ["a", "b"]}}


def ex_run_tool(call, registry):
    block = {"type": "tool_result", "tool_use_id": call.id}
    try:
        return {**block, "content": str(registry[call.name](**call.input))}
    except Exception as error:
        return {**block, "content": repr(error), "is_error": True}
```

## 03_the_agent_loop.py
```python
def ex_agent(client, task, tools, token_budget):
    messages, total = [{"role": "user", "content": task}], 0
    while True:
        response = client.messages.create(model=MODEL, max_tokens=500, messages=messages)
        total += response.usage.input_tokens + response.usage.output_tokens
        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text"), total
        if total > token_budget:
            return "over budget", total
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": c.id,
             "content": str(tools[c.name](**c.input))}
            for c in response.content if c.type == "tool_use"]})


def ex_needs_approval(calls, risky):
    return [c.id for c in calls if c.name in risky]
```
