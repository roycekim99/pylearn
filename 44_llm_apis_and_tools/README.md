# LLM APIs and tool use

A program talks to a model by sending a list of messages and reading back a
list of content blocks. With tool use the model can also ask your program to
run a function. The lessons use a fake client shaped like Anthropic's Python
SDK, so they cost nothing and give the same answer every run.

Goals:
- send a conversation and read the text, stop reason and token counts
- describe a function as a tool and run the call the model asks for
- write the loop that keeps going until the model is done, with a limit

Read in order: `01_messages.py`, `02_tool_use.py`, `03_the_agent_loop.py`.

Feeds: FDE roadmap goals 10 (RAG with checked citations), 11 (LLM gateway) and
12 (agent orchestration).

No installs and no API key needed. `fake_llm.py` stands in for the SDK. The
last section of lesson 1 can call the real API, which is billed to your key:

    python3 -m pip install anthropic
    export ANTHROPIC_API_KEY=...        # your own key, never written in a file
    export PYLEARN_LIVE=1

Unless all three are there it says it was skipped.
