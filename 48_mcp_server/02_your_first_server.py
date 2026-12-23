"""
your first MCP server, and a client that calls it

The official mcp SDK turns typed functions into a server, so you never write
the JSON from lesson 1 by hand. Open shop_server.py beside this file. You
should know async and await (Chapter 16). This is a real, working server.
"""

import asyncio
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

sdk = need("mcp.server.mcpserver", '"mcp>=2"')

# ===========================================================================
# 1. The server
# ===========================================================================
section("1. The server")

if sdk:
    import shop_server
    from mcp import Client, StdioServerParameters

    demo("shop_server.stock_level('tea')")        # still an ordinary function
note("Two functions with @mcp.tool() above them, then mcp.run(). That is all",
     "of shop_server.py.")

# ===========================================================================
# 2. Call it over stdio, the way a host does
# ===========================================================================
section("2. Call it over stdio, the way a host does")


# The client starts the server as a second program and talks to it through its
# stdin and stdout. sys.executable is the Python that is running this lesson.
async def visit() -> None:
    server = StdioServerParameters(command=sys.executable, args=[shop_server.__file__])
    async with Client(server) as client:
        listed = await client.list_tools()
        for tool in listed.tools:
            print(f"  {tool.name:<12} {tool.description}")
            print(f"  {'':<12} {tool.input_schema['properties']}")
        for name, arguments in [("stock_level", {"item": "tea"}),
                                ("low_stock", {}),
                                ("stock_level", {"item": "car"})]:
            result = await client.call_tool(name, arguments)
            print(f"  {name}{arguments} -> {result.content[0].text!r} error={result.is_error}")


note("visit() asks for the list, then calls three tools.")
if sdk:
    asyncio.run(visit())
note("The list came from your type hints and docstrings. The bad item came back",
     "as an error the model can read, and the server kept running.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

PRICES = {"tea": 6, "mug": 9}


def ex_price(item: str) -> int:
    """
    The price of one item, from PRICES. Ignore capitals and outer spaces.
    Raise KeyError for an item that is not sold. ex_price(" Tea ") -> 6
    """
    todo()


def ex_total(basket: dict) -> int:
    """The cost of {item: count}, using ex_price. ex_total({"tea": 2}) -> 12"""
    todo()


def ex_build_server():
    """
    Your first server. Import MCPServer from mcp.server.mcpserver, make
    MCPServer("prices", log_level="WARNING"), add
    ex_price as a tool called "price" (hint: server.add_tool takes name= and
    description=), and return the server. Do not call run() here.
    """
    todo()


async def ex_ask(server, name: str, arguments: dict) -> str:
    """
    Open a Client on the server, call the tool and return the text of the first
    content block. Client(server) also works with a server object in memory.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def raises_key_error():
    try:
        ex_price("car")
    except KeyError:
        return True
    return False


def offered():
    async def look():
        async with Client(ex_build_server()) as client:
            tools = (await client.list_tools()).tools
            sold = await client.call_tool("price", {"item": "mug"})
            return [t.name for t in tools], sold.content[0].text
    return asyncio.run(look())


check("price", ex_price, 6, " Tea ")
check("price unknown", raises_key_error, True)
check("total", ex_total, 21, {"tea": 2, "mug": 1})
if sdk:
    check("build_server", offered, (["price"], "9"))
    check("ask", lambda: asyncio.run(ex_ask(shop_server.mcp, "low_stock", {"below": 3})),
          lambda text: "mug" in text or "kettle" in text)
else:
    skip("build_server, ask", "need mcp")
summary()
