"""
When to leave pure Python: numpy, ctypes, processes, Cython, Rust

Sometimes the honest answer is "not in pure Python". This lesson maps the
exits: numpy/pandas/polars (by name; not installed here), ctypes to call
C from the stdlib with a tiny working example, multiprocessing for CPU
parallelism, and the compile-to-native family (Cython, mypyc, PyO3). It
ends with the rule that comes before all of them. You should know lessons
01-05 and chapter 16 (concurrency). Why it matters: knowing the exits
stops you from rewriting your whole program in Rust to fix one loop.
"""

import ctypes
import ctypes.util
import importlib.util
import os
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. numpy / pandas / polars: vectorise instead of loop
# ===========================================================================
section("1. numpy / pandas / polars: vectorise instead of loop")

for name in ("numpy", "pandas", "polars"):
    found = importlib.util.find_spec(name) is not None
    print(f"  {name:<8} installed here: {found}")
note("numpy: typed N-dimensional arrays; a loop over 10M floats becomes one",
     "  C call (a.sum(), a * 2, a[a > 0]). 10-100x faster, 8 bytes per float",
     "  instead of ~32. Everything scientific sits on top of it.",
     "pandas: labelled tables (DataFrame) on numpy; groupby/join/resample.",
     "polars: a newer DataFrame library in Rust; multi-threaded, lazy query",
     "  plans; often 5-20x faster than pandas on big tables.",
     "Rule: if your hot loop is 'for each number in a big list', numpy.",
     "Install with: python3 -m pip install numpy   (not done in this course).")

# What vectorisation replaces, in pure Python:
temps_c = [20.0 + (i % 50) / 10 for i in range(100_000)]
temps_f = [c * 9 / 5 + 32 for c in temps_c]           # numpy: temps_c * 9 / 5 + 32
demo("temps_f[:3]")

# ===========================================================================
# 2. ctypes: call C from the stdlib, no compiler needed
# ===========================================================================
section("2. ctypes: call C from the stdlib, no compiler needed")

# libc is already loaded in every process. ctypes can reach its functions.
libc_name = ctypes.util.find_library("c")
demo("libc_name")
try:
    libc = ctypes.CDLL(libc_name)
    libc.strlen.argtypes = [ctypes.c_char_p]           # ALWAYS declare types ...
    libc.strlen.restype = ctypes.c_size_t              # ... or you get garbage/segfaults
    demo("libc.strlen(b'cluster')")
    demo("libc.abs(-42)")
    libc.strlen.argtypes = None                        # misuse: pass a str, get nonsense/error
    demo("libc.strlen('cluster')")
except (OSError, AttributeError) as exc:
    print(f"  (ctypes demo skipped on this platform: {exc})")
note("ctypes is for calling EXISTING shared libraries (.so/.dylib/.dll):",
     "vendor SDKs, libsodium, your own C. It cannot speed up Python code by",
     "itself, and every wrong argtype is a potential crash, not an exception.",
     "cffi (third party) is the friendlier cousin.")

# ===========================================================================
# 3. multiprocessing: CPU-bound work across cores
# ===========================================================================
section("3. multiprocessing: CPU-bound work across cores")

demo("os.cpu_count()")
note("Threads do not run Python bytecode in parallel (the GIL, chapter 16).",
     "multiprocessing.Pool / concurrent.futures.ProcessPoolExecutor start",
     "separate interpreters, each with its own GIL, and pickle work to them.",
     "Good: 8 cores -> ~8x on embarrassingly parallel CPU work.",
     "Costs: process startup (~50-200 ms each), pickling arguments and",
     "results, no shared memory by default.",
     "NOT demonstrated live here: on macOS/Windows the 'spawn' start method",
     "re-imports the main script in every worker. A lesson file with code at",
     "module level (like this one) would re-run itself in each child. That",
     "is WHY multiprocessing code must live under if __name__ == '__main__'.")
# A sketch, not executed:
print("""  from concurrent.futures import ProcessPoolExecutor
  if __name__ == "__main__":
      with ProcessPoolExecutor() as pool:
          results = list(pool.map(cpu_heavy, chunks))""")

# ===========================================================================
# 4. Compile it: Cython, mypyc, Rust + PyO3
# ===========================================================================
section("4. Compile it: Cython, mypyc, Rust + PyO3")

note("Cython: Python-superset -> C. Add `cdef int i` type declarations to",
     "  a hot function and get 10-100x. Oldest, most mature, used by numpy,",
     "  scikit-learn, lxml. Needs a C compiler at build time.",
     "mypyc: compiles TYPE-HINTED ordinary Python to C extensions (it is",
     "  how mypy and black ship). 2-5x on typical code, no new syntax.",
     "Rust + PyO3 (+ maturin): write the hot module in Rust, expose it as a",
     "  Python extension. Memory safe, fearless threads, great tooling; this",
     "  is what polars, pydantic-core, ruff and uv chose.",
     "numba: a JIT for numeric functions (@njit); shines with numpy arrays.",
     "All of them: keep the Python API, replace the INSIDE of the hot path.")

# ===========================================================================
# 5. The rule: measure, then optimise the hot 3%
# ===========================================================================
section("5. The rule: measure, then optimise the hot 3%")

note("Knuth: 'premature optimization is the root of all evil (or at least",
     "most of it) in programming' — and the rest of the sentence: 'yet we",
     "should not pass up our opportunities in that critical 3%'.",
     "The order of operations, every time:",
     "  1. Make it correct. Write a test.",
     "  2. Measure (lesson 01). Is it actually too slow for the USER?",
     "  3. Profile (lesson 02). Find the 3%.",
     "  4. Fix the algorithm / data structure (lessons 03-04).",
     "  5. Only then: interpreter tricks (05), numpy, C, Rust (06).",
     "  6. Re-measure. Delete optimisations that didn't pay for themselves.")

# A profile usually looks like this: a few functions own almost everything.
profile = {"parse": 0.62, "render": 0.21, "validate": 0.09, "log": 0.04,
           "config": 0.02, "argv": 0.01, "banner": 0.01}
running, covered = 0.0, []
for fn, share in sorted(profile.items(), key=lambda kv: -kv[1]):
    running += share
    covered.append(fn)
    if running >= 0.8:
        break
demo("covered")
note("Two functions out of seven cover 83% of the time. Optimising `banner`",
     "cannot gain more than 1% no matter how brilliantly you do it.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_c_strlen(data: bytes) -> int:
    """
    Return the length of the NUL-terminated byte string `data` by calling
    libc's strlen through ctypes (not len()). Set argtypes/restype.
    ex_c_strlen(b'cluster') -> 7; ex_c_strlen(b'ab\\x00cd') -> 2 (C stops at
    the first NUL; Python's len would say 5). Hint: ctypes.CDLL(
    ctypes.util.find_library('c')).
    """
    todo()


def ex_hot_set(profile: dict, threshold: float = 0.8) -> list[str]:
    """
    profile maps function name -> fraction of total time (sums to ~1.0).
    Return the names, largest share first, of the smallest prefix whose
    shares add up to at least `threshold`. ex_hot_set({'a': 0.5, 'b': 0.3,
    'c': 0.2}) -> ['a', 'b']; with threshold=0.5 -> ['a']. Empty -> [].
    """
    todo()


def ex_choose_tool(workload: str) -> str:
    """
    A tiny decision table. Return exactly one of 'numpy', 'multiprocessing',
    'ctypes', 'asyncio', 'pure python' for these workload strings:
      'array math'        -> 'numpy'
      'cpu parallel'      -> 'multiprocessing'
      'call C library'    -> 'ctypes'
      'many network calls'-> 'asyncio'
      anything else       -> 'pure python'
    (Yes, it is a dict lookup. The point is that you can state the table.)
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("c_strlen", ex_c_strlen, 7, b"cluster")
check("c_strlen: stops at NUL", ex_c_strlen, 2, b"ab\x00cd")
check("hot_set", ex_hot_set, ["a", "b"], {"a": 0.5, "b": 0.3, "c": 0.2})
check("hot_set: threshold 0.5", ex_hot_set, ["a"], {"a": 0.5, "b": 0.3, "c": 0.2}, 0.5)
check("hot_set: empty", ex_hot_set, [], {})
check("choose_tool", ex_choose_tool, "numpy", "array math")
check("choose_tool: default", ex_choose_tool, "pure python", "string formatting")

summary()
