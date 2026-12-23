"""
A complete MCP server with two tools, for a very small tea shop.

Start it yourself with `python3 shop_server.py` and it will sit and wait,
because an MCP client is supposed to start it and talk to it through stdin and
stdout. Stop it with Ctrl+C. Lesson 2 walks through it.
"""

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

STOCK = {"tea": 4, "mug": 0, "kettle": 2}

# The name is what an app shows next to your tools. log_level keeps it quiet.
mcp = MCPServer("shop", log_level="WARNING")


# The SDK builds the tool's description from what you already wrote: the
# function name, the docstring and the type hints.
@mcp.tool()
def stock_level(item: str) -> int:
    """How many of one item are in stock."""
    if item not in STOCK:
        # A ToolError's message reaches the model, so it can try again. The
        # message of any other exception is kept on the server.
        raise ToolError(f"unknown item {item!r}, try one of {sorted(STOCK)}")
    return STOCK[item]


@mcp.tool()
def low_stock(below: int = 1) -> list[str]:
    """The items with fewer than `below` left."""
    return sorted(item for item, count in STOCK.items() if count < below)


if __name__ == "__main__":
    mcp.run()          # stdio is the default transport
