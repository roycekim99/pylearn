# Async and httpx

A gateway or an agent spends most of its time waiting for other servers. With
`async` and `await` one program can wait for many of them at once. `httpx` is
the HTTP client most Python AI code uses, and it has an async version.

Goals:
- write coroutines and run many of them together
- limit how many run at once, and give up on slow ones
- send requests with `httpx`, and test that code without a network

Read in order: `01_async_basics.py`, `02_limits_and_timeouts.py`,
`03_httpx.py`.

Feeds: FDE roadmap goal 11 (LLM gateway, FDE course chapter 11).

Lessons 1 and 2 need no installs. Lesson 3 uses httpx:

    python3 -m pip install httpx

Without it, the lesson still runs and says which checks it skipped. Nothing
here touches the network: "slow work" is `asyncio.sleep`, and httpx talks to
a fake transport inside your own program.
