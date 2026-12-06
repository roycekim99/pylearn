# Concurrency

Most programs spend a lot of time waiting: for a disk, for another machine,
for a user. Concurrency is how you get other work done during the wait. This
chapter covers the three tools the standard library gives you (threads,
processes and asyncio), the lock Python itself holds (the GIL), and how to
pick between them.

Goals:
- start and join threads, and protect shared data with a lock
- hand work to threads through a queue or a `concurrent.futures` pool
- explain what the GIL does and which kind of work it slows down
- use processes for CPU work in a way that also works on Windows and macOS
- write coroutines with `async` and `await`, and run many at once

Read in order: `01_threads_and_locks.py`, `02_queues_and_pools.py`,
`03_the_gil.py`, `04_processes.py`, `05_asyncio.py`, `06_choosing.py`.

Nothing here touches the network. "Slow work" is a short `time.sleep` or a
loop that keeps the processor busy.

The most any lesson starts, for the worked solutions as well:

| Lesson | Threads started | Processes started |
|---|---|---|
| 01 | 30 | 0 |
| 02 | 30 | 0 |
| 03 | 20 | 0 |
| 04 | 16 | 12 |
| 05 | 6 | 0 |
| 06 | 30 | 0 |

At most 2 worker processes are alive at a time in lesson 04.

You should already have done Chapter 07 (exceptions), Chapter 10
(generators) and Chapter 12 (context managers).
