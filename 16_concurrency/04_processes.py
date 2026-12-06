"""
Processes: real parallel work

A *process* is a whole separate Python with its own memory and its own GIL,
so processes can compute at the same time. You should have done lessons
01-03 and know `if __name__ == "__main__":` (Chapter 08). In real code you
reach for processes when Python itself is the thing doing the heavy work.
"""

import multiprocessing as mp
import os
from concurrent.futures import ProcessPoolExecutor

from toolkit import section, note, demo, todo, check, summary, exercises_block

# This lesson starts new processes with "spawn": a fresh Python that IMPORTS
# THIS FILE to find your functions. Windows and macOS do this by default, and
# asking for it here makes every computer behave the same.
SPAWN = mp.get_context("spawn")

# Because the child imports this file, everything that DOES something sits
# under `if __name__ == "__main__":`. In a child, __name__ is "__mp_main__",
# so it only picks up the imports and the functions. Forget the guard and
# each child tries to start children of its own, and Python stops you with
# a RuntimeError.


def who_am_i(label):
    return label, os.getpid(), __name__


def sum_of_squares(n):
    return sum(i * i for i in range(n))


shared_list = []


def append_in_child(item):
    shared_list.append(item)
    return list(shared_list)


def send_report(outbox, host):
    outbox.put(f"report from {host}")


def reciprocal(n):
    return 1 / n


def sum_range(r):
    return sum(r)                       # used by one of the exercises


# ===========================================================================
# 1. A process has its own identity
# ===========================================================================
if __name__ == "__main__":
    section("1. A process has its own identity")
    with ProcessPoolExecutor(max_workers=1, mp_context=SPAWN) as pool:
        label, child_pid, child_name = pool.submit(who_am_i, "worker").result()
    demo("child_pid != os.getpid()")
    demo("__name__, child_name")        # the parent and the child see different names
    note("The same file, imported twice under two different names.")

# ===========================================================================
# 2. map across workers
# ===========================================================================
if __name__ == "__main__":
    section("2. map across workers")
    sizes = [1000, 2000, 3000, 4000]
    with ProcessPoolExecutor(max_workers=2, mp_context=SPAWN) as pool:
        demo("list(pool.map(sum_of_squares, sizes))")
        # chunksize sends several items per trip. Use it for many tiny items.
        demo("sum(pool.map(sum_of_squares, range(200), chunksize=50))")
    note("Starting a process takes far longer than starting a thread, and every",
         "argument and result is copied across. Small jobs get slower, not faster.")

# ===========================================================================
# 3. Memory is not shared
# ===========================================================================
if __name__ == "__main__":
    section("3. Memory is not shared")
    with ProcessPoolExecutor(max_workers=1, mp_context=SPAWN) as pool:
        demo("pool.submit(append_in_child, 'a').result()")
        demo("pool.submit(append_in_child, 'b').result()")   # same worker, it remembers
    demo("shared_list")                 # the parent's list never changed
    note("Send data in as arguments and get it back as return values.")

# ===========================================================================
# 4. What can cross over
# ===========================================================================
if __name__ == "__main__":
    section("4. What can cross over")
    # Data is turned into bytes with *pickle* (Chapter 06). Plain data and
    # top-level functions work. Lambdas, locks and open files do not.
    import pickle
    demo("len(pickle.dumps({'host': 'app-01', 'ports': [22, 80]})) > 0")
    demo("pickle.dumps(sum_of_squares) is not None")   # stored by NAME, not by code
    demo("pickle.dumps(lambda: 1)")

# ===========================================================================
# 5. Errors travel back
# ===========================================================================
if __name__ == "__main__":
    section("5. Errors travel back")
    with ProcessPoolExecutor(max_workers=1, mp_context=SPAWN) as pool:
        failing = pool.submit(reciprocal, 0)
        demo("type(failing.exception()).__name__")
        demo("failing.result()")

# ===========================================================================
# 6. One process by hand
# ===========================================================================
if __name__ == "__main__":
    section("6. One process by hand")
    outbox = SPAWN.Queue()
    p = SPAWN.Process(target=send_report, args=(outbox, "storage-01"))
    p.start()
    demo("outbox.get(timeout=20)")      # read BEFORE join, or a big result can jam
    p.join()
    demo("p.exitcode")
    note("A pool is the better choice almost every time. Use Process when you",
         "want one long-running helper that you manage yourself.")

# ===========================================================================
# EXERCISES
# ===========================================================================
if __name__ == "__main__":
    exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.
# Use mp_context=SPAWN and at most 2 workers.

def ex_map_in_processes(fn, items: list) -> list:
    """
    Return [fn(item) for each item], computed in a ProcessPoolExecutor with
    2 workers. fn is a top-level function.
    """
    todo()


def ex_chunks(n: int, parts: int) -> list:
    """
    No processes here: split range(n) into `parts` ranges that cover it in
    order, with sizes differing by at most 1. This is how you cut up a job.
    ex_chunks(10, 3) -> [range(0, 4), range(4, 7), range(7, 10)].
    """
    todo()


def ex_parallel_sum(n: int) -> int:
    """
    Sum range(n) using 2 worker processes: cut it with ex_chunks, send
    sum_range over the pieces, and add up the answers.
    """
    todo()


def ex_error_name(fn, arg) -> str:
    """
    Run fn(arg) in one worker process. Return "ok" if it worked, otherwise
    the class name of the exception it raised.
    ex_error_name(reciprocal, 0) -> "ZeroDivisionError".
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _in_child(x):
    return x * 2, mp.parent_process() is not None


if __name__ == "__main__":
    check("map_in_processes", ex_map_in_processes, [(2, True), (4, True), (6, True)],
          _in_child, [1, 2, 3])
    check("chunks", ex_chunks, [range(0, 4), range(4, 7), range(7, 10)], 10, 3)
    check("chunks exact", ex_chunks, [range(0, 2), range(2, 4)], 4, 2)
    check("parallel_sum", ex_parallel_sum, 499999500000, 1_000_000)
    check("error_name", ex_error_name, "ZeroDivisionError", reciprocal, 0)
    check("error_name ok", ex_error_name, "ok", reciprocal, 4)

    summary()
