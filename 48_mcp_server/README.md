# Your first MCP server

MCP, the Model Context Protocol, is a shared way for an AI app such as Claude
Desktop to find and call functions that you wrote. You write the server once,
and any app that speaks MCP can use it. In chapter 44 your own program handed
the tools to the model. Here your program offers them to somebody else's app.

Goals:
- read the messages that a client and a server send each other
- write a server with the official `mcp` Python SDK and call it over stdio
- connect the server to Claude Desktop or Claude Code

Read in order: `01_a_tool_is_a_function.py`, `02_your_first_server.py`,
`03_connect_it_to_claude.py`. The server itself is `shop_server.py`.

Feeds: FDE roadmap goal 12 (agent orchestration).

No API key is needed. Lesson 2 uses the SDK, version 2 or newer:

    python3 -m pip install "mcp>=2"

Without it the lesson runs and says which checks were skipped.
