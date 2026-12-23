# Solutions

## 01_a_tool_is_a_function.py
```python
def ex_request(number, method, params=None):
    message = {"jsonrpc": "2.0", "id": number, "method": method}
    return message if params is None else {**message, "params": params}


def ex_describe(function):
    names = list(inspect.signature(function).parameters)
    return {"name": function.__name__, "description": inspect.getdoc(function),
            "inputSchema": {"type": "object",
                            "properties": {n: {"type": "string"} for n in names},
                            "required": names}}


def ex_handle(message, registry):
    params = message["params"]
    try:
        text, failed = str(registry[params["name"]](**params["arguments"])), False
    except Exception as error:
        text, failed = repr(error), True
    return {"jsonrpc": "2.0", "id": message["id"],
            "result": {"content": [{"type": "text", "text": text}], "isError": failed}}
```

## 02_your_first_server.py
```python
def ex_price(item):
    return PRICES[item.strip().lower()]


def ex_total(basket):
    return sum(ex_price(item) * count for item, count in basket.items())


def ex_build_server():
    server = sdk.MCPServer("prices", log_level="WARNING")
    server.add_tool(ex_price, name="price", description="The price of one item.")
    return server


async def ex_ask(server, name, arguments):
    async with Client(server) as client:
        result = await client.call_tool(name, arguments)
        return result.content[0].text
```

## 03_connect_it_to_claude.py
```python
def ex_entry(python, script):
    return {"command": python, "args": [script]}


def ex_add_server(config, name, entry):
    servers = {**config.get("mcpServers", {}), name: entry}
    return {**config, "mcpServers": servers}


def ex_relative_paths(config):
    from pathlib import PurePosixPath

    def relative(server):
        scripts = [a for a in server["args"] if a.endswith(".py")]
        return any(not PurePosixPath(p).is_absolute()
                   for p in [server["command"], *scripts[:1]])

    return sorted(n for n, s in config["mcpServers"].items() if relative(s))
```
