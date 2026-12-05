"""
Interpreter-level tuning: name lookup, calls, dis and the 3.11+ VM

Once the algorithm is right, the remaining cost is how CPython executes
your code: every global lookup is a dict probe, every attribute lookup
walks the MRO, every call builds a frame. This lesson measures those,
reads bytecode with `dis` so you SEE the difference, and explains what
the specialising interpreter (3.11+) and the experimental JIT (3.13+)
already do for you. You should know lessons 01 and 04 and chapter 04.
Why it matters: you only do this in a proven hot loop, and you should
know what to look for when you get there.
"""

import dis
import sys
import timeit

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Local vs global vs attribute lookup
# ===========================================================================
section("1. Local vs global vs attribute lookup")

LIMIT = 50
data = [i % 100 for i in range(50_000)]

def count_global():
    n = 0
    for x in data:                 # `data`, `LIMIT` are globals: dict lookup each time
        if x > LIMIT:
            n += 1
    return n

def count_local(data=data, limit=LIMIT):   # defaults bind them as fast locals
    n = 0
    for x in data:
        if x > limit:
            n += 1
    return n

demo("count_global() == count_local()")
demo("round(timeit.timeit(count_global, number=20), 4)")
demo("round(timeit.timeit(count_local, number=20), 4)")
note("Locals live in an array indexed by position (LOAD_FAST); globals and",
     "builtins are dict lookups (LOAD_GLOBAL). Attributes (self.x, math.sqrt)",
     "are slower still. The gap is small per op; it matters in a hot loop.")

# ===========================================================================
# 2. Bound-method caching in hot loops
# ===========================================================================
section("2. Bound-method caching in hot loops")

def collect_attr(n):
    out = []
    for i in range(n):
        out.append(i)              # looks up `append` on `out` every iteration
    return out

def collect_bound(n):
    out = []
    append = out.append            # bind once: a bound method object
    for i in range(n):
        append(i)
    return out

def collect_comp(n):
    return [i for i in range(n)]   # the comprehension wins anyway

demo("round(timeit.timeit(lambda: collect_attr(200_000), number=1), 4)")
demo("round(timeit.timeit(lambda: collect_bound(200_000), number=1), 4)")
demo("round(timeit.timeit(lambda: collect_comp(200_000), number=1), 4)")
note("Since 3.11 the specialising interpreter caches attribute lookups",
     "inline, so the bound-method trick gains less than it used to.",
     "A comprehension or a builtin (list(range(n))) is usually the real win.")

# ===========================================================================
# 3. Function call overhead
# ===========================================================================
section("3. Function call overhead")

def add(a, b):
    return a + b

def sum_calls(n):
    t = 0
    for i in range(n):
        t = add(t, i)              # one Python call per element
    return t

def sum_inline(n):
    t = 0
    for i in range(n):
        t = t + i
    return t

demo("round(timeit.timeit(lambda: sum_calls(200_000), number=1), 4)")
demo("round(timeit.timeit(lambda: sum_inline(200_000), number=1), 4)")
demo("round(timeit.timeit(lambda: sum(range(200_000)), number=1), 5)")
note("A Python-level call costs ~50-100 ns (frame, args). Pushing the loop",
     "into C (sum, map, str.join, sorted) removes BOTH the call and the loop.")

# ===========================================================================
# 4. Comprehension vs loop vs map
# ===========================================================================
section("4. Comprehension vs loop vs map")

words = ["storage-01", "gateway-01", "app-01", "build-01"] * 25_000

def upper_loop():
    out = []
    for w in words:
        out.append(w.upper())
    return out

demo("round(timeit.timeit(upper_loop, number=1), 4)")
demo("round(timeit.timeit(lambda: [w.upper() for w in words], number=1), 4)")
demo("round(timeit.timeit(lambda: list(map(str.upper, words)), number=1), 4)")
note("map with a C function (str.upper) avoids any Python frame per item.",
     "map with a lambda loses that edge; then the comprehension is as good.")

# ===========================================================================
# 5. dis: look at the bytecode of two equivalent snippets
# ===========================================================================
section("5. dis: look at the bytecode of two equivalent snippets")

def square_pow(x):
    return x ** 2

def square_mul(x):
    return x * x

# dis.dis prints a human table: line number, offset, opname, argument.
dis.dis(square_mul)

# dis.get_instructions yields Instruction objects you can inspect in code.
def opnames(fn):
    return [i.opname for i in dis.get_instructions(fn)]

demo("opnames(square_pow)")
demo("opnames(square_mul)")
demo("[(i.opname, i.argrepr) for i in dis.get_instructions(square_pow) if i.opname == 'BINARY_OP']")
demo("round(timeit.timeit(lambda: square_pow(7), number=200_000), 4)")
demo("round(timeit.timeit(lambda: square_mul(7), number=200_000), 4)")
demo("opnames(count_local)[:6]")
note("Both are one BINARY_OP; ** must handle negative/float exponents so it",
     "is slower. Opcode names change between versions (3.11 renamed many,",
     "3.14 added LOAD_FAST_BORROW); read dis for the SHAPE, not the names.")

# ===========================================================================
# 6. The compiler already folds constants
# ===========================================================================
section("6. The compiler already folds constants")

def seconds_per_day():
    return 24 * 60 * 60             # computed at compile time

demo("seconds_per_day.__code__.co_consts")           # 86400 is already there
demo("compile('(1, 2) + (3,)', '<x>', 'eval').co_consts")
demo("compile('x in {1, 2}', '<x>', 'eval').co_consts")   # set literal -> frozenset const
note("Constant folding, constant tuples, `in {...}` -> frozenset: the",
     "compiler's optimiser does these. Don't hand-fold constants for speed;",
     "do name them for readability.")

# ===========================================================================
# 7. What the modern interpreter does for you (3.11+ / 3.13+)
# ===========================================================================
section("7. What the modern interpreter does for you (3.11+ / 3.13+)")

note("3.11: specialising adaptive interpreter. Hot bytecodes rewrite",
     "  themselves into type-specialised forms (LOAD_ATTR_INSTANCE_VALUE,",
     "  BINARY_OP_ADD_INT...). Pure-Python code got ~25% faster for free.",
     "3.12: comprehensions inlined (no hidden function call per comp).",
     "3.13: experimental copy-and-patch JIT (off by default, build flag).",
     "3.14: JIT still opt-in via PYTHON_JIT=1 on builds that include it;",
     "  free-threaded (no-GIL) build available as a separate binary.")
demo("sys.version_info[:2]")
# 3.11+: dis.dis(fn, adaptive=True) shows the specialised opcodes after warm-up.
demo("'adaptive' in dis.dis.__code__.co_varnames")
jit_api = getattr(sys, "_jit", None)                # 3.14+: sys._jit.is_enabled()
demo("jit_api.is_enabled() if jit_api else 'no sys._jit on this build/version'")
note("Takeaway: the interpreter is getting better at exactly the things",
     "this lesson hand-tunes. Measure on YOUR version before 'optimising'.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_opnames(fn) -> list[str]:
    """
    Return the list of bytecode operation names of fn in order, using
    dis.get_instructions (not the text output). For `def f(): return 1`
    the result contains 'RETURN_CONST' or ('LOAD_CONST' then 'RETURN_VALUE')
    depending on the Python version; the check only asserts that every
    item is an uppercase string and that 'LOAD_FAST' appears for a function
    that reads a parameter.
    """
    todo()


def ex_folded_constant(expr: str):
    """
    Compile `expr` (mode 'eval') and return the folded constant value if
    the compiler reduced the whole expression to a single constant, else
    None. ex_folded_constant('2 ** 10') -> 1024; ex_folded_constant('x + 1')
    -> None. Hint: look at .co_consts and .co_names of the code object.
    """
    todo()


def ex_hot_loop_sum(n: int) -> int:
    """
    Return sum(i * i for i in range(n)) but make it FAST: the check requires
    n = 2_000_000 to finish in under 0.6 s. A plain Python for-loop takes
    longer than that on most machines; a generator inside sum() or the
    closed-form formula n(n-1)(2n-1)/6 passes. Hint: pushing the loop into
    C or into arithmetic is the whole lesson.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _reads_param(a):
    return a + 1


def _hot_loop_check():
    import time
    t0 = time.perf_counter()
    v = ex_hot_loop_sum(2_000_000)
    return v == sum(i * i for i in range(2_000_000)), time.perf_counter() - t0 < 0.6


check("opnames: uppercase strings", ex_opnames,
      lambda r: r and all(isinstance(o, str) and o.isupper() for o in r), _reads_param)
check("opnames: LOAD_FAST present", ex_opnames,
      lambda r: any(o.startswith("LOAD_FAST") for o in r), _reads_param)
check("folded_constant", ex_folded_constant, 1024, "2 ** 10")
check("folded_constant: not foldable", ex_folded_constant, None, "x + 1")
check("hot_loop_sum: 2M in < 0.6s", _hot_loop_check, (True, True))

summary()
