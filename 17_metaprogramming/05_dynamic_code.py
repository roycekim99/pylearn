"""
Dynamic code: eval, exec, compile and the ast module

Python can turn strings into code at runtime. eval/exec are the blunt
tools (powerful, dangerous); the ast module is the precise one: parse
source into a tree, inspect or rewrite it, then compile what you approve.
You should know chapter 04 (functions) and lesson 01 (introspection).
Why it matters: pytest's assertion rewriting, dataclasses, Jinja, black,
ruff, and every "safe expression" feature in a config file use ast.
"""

import ast

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. eval / exec with explicit namespaces
# ===========================================================================
section("1. eval / exec with explicit namespaces")

# eval: ONE expression -> value.  exec: statements -> None (side effects).
demo("eval('2 ** 10')")
demo("exec('y = 2 ** 10')")
# Always pass namespaces. Without them, eval/exec read AND WRITE your
# module globals, which is how "where did that variable come from" bugs start.
ns = {}
exec("def cube(n):\n    return n ** 3\nk = cube(3)", ns)
demo("ns['k']")
demo("ns['cube'](2)")
demo("sorted(k for k in ns if not k.startswith('__'))")
# Separate globals and locals: reads come from both, writes go to locals.
g, loc = {"base": 10}, {}
exec("result = base + 1", g, loc)
demo("loc, 'result' in g")

# ===========================================================================
# 2. Why eval of untrusted input is game over
# ===========================================================================
section("2. Why eval of untrusted input is game over")

# Even with builtins removed, Python's object graph leads back to everything.
sandbox = {"__builtins__": {}}
demo("eval('abs(-1)', sandbox)")                    # NameError: builtins gone...
demo("eval('().__class__.__base__.__subclasses__()[0]', sandbox)")  # ...but object is reachable
note("From object.__subclasses__() an attacker walks to os/subprocess.",
     "There is no safe eval() of untrusted strings. Use ast (section 5),",
     "json.loads, ast.literal_eval, or a real parser instead.")
demo("ast.literal_eval('[1, 2.5, \"x\", (3, None)]')")
demo("ast.literal_eval('__import__(\"os\")')")      # only literals allowed

# ===========================================================================
# 3. compile() and code objects
# ===========================================================================
section("3. compile() and code objects")

code = compile("a * b + 1", "<calc>", "eval")       # modes: 'eval', 'exec', 'single'
demo("type(code).__name__")
demo("eval(code, {'a': 6, 'b': 7})")                # precompiled: reuse in a loop
demo("code.co_names")                               # global names it references
demo("code.co_consts")

def tally(readings, limit=50):
    total = 0
    for r in readings:
        if r > limit:
            total += r
    return total

# Every function carries its code object.
demo("tally.__code__.co_varnames")                  # params first, then locals
demo("tally.__code__.co_argcount")
demo("tally.__code__.co_firstlineno")
demo("tally.__code__.co_filename.rsplit('/', 1)[-1]")
note("co_varnames is what debuggers show as 'Locals'. Chapter 18 lesson 05",
     "uses dis to read the bytecode inside co_code.")

# ===========================================================================
# 4. ast: parse, dump, walk, NodeVisitor
# ===========================================================================
section("4. ast: parse, dump, walk, NodeVisitor")

src = "total = price * qty + shipping(qty)"
tree = ast.parse(src)
demo("type(tree).__name__, type(tree.body[0]).__name__")
print(ast.dump(tree.body[0].value, indent=2)[:220] + " ...")
# ast.walk yields every node, breadth-first. Good for counting/collecting.
demo("sorted({type(n).__name__ for n in ast.walk(tree)})")
demo("[n.id for n in ast.walk(tree) if isinstance(n, ast.Name)]")


class NameCollector(ast.NodeVisitor):
    """visit_<NodeType> methods are dispatched automatically."""
    def __init__(self):
        self.loaded, self.stored = set(), set()

    def visit_Name(self, node):
        (self.stored if isinstance(node.ctx, ast.Store) else self.loaded).add(node.id)
        self.generic_visit(node)                    # keep walking children


nc = NameCollector()
nc.visit(tree)
demo("sorted(nc.loaded), sorted(nc.stored)")
demo("ast.unparse(tree)")                           # tree -> source (3.9+)

# ===========================================================================
# 5. NodeTransformer: rewriting an expression
# ===========================================================================
section("5. NodeTransformer: rewriting an expression")


class SquareToMul(ast.NodeTransformer):
    """Rewrite x ** 2 into x * x (a real peephole optimisation)."""
    def visit_BinOp(self, node):
        self.generic_visit(node)                    # transform children first
        if (isinstance(node.op, ast.Pow) and isinstance(node.right, ast.Constant)
                and node.right.value == 2):
            return ast.BinOp(left=node.left, op=ast.Mult(), right=node.left)
        return node


expr = ast.parse("a ** 2 + b ** 2", mode="eval")
new = ast.fix_missing_locations(SquareToMul().visit(expr))   # new nodes need line numbers
demo("ast.unparse(new)")
demo("eval(compile(new, '<rewritten>', 'eval'), {'a': 3, 'b': 4})")
note("Return a node to replace, the same node to keep, None to delete.",
     "pytest rewrites `assert a == b` this way to print both sides.")

# ===========================================================================
# 6. A safe calculator via ast whitelisting
# ===========================================================================
section("6. A safe calculator via ast whitelisting")

ALLOWED = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Name,
           ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
           ast.USub, ast.UAdd, ast.Load)


def safe_eval(expr: str, **variables):
    tree = ast.parse(expr, mode="eval")
    for node in ast.walk(tree):
        if not isinstance(node, ALLOWED):
            raise ValueError(f"disallowed: {type(node).__name__}")
        if isinstance(node, ast.Constant) and not isinstance(node.value, (int, float)):
            raise ValueError(f"disallowed constant: {node.value!r}")
        if isinstance(node, ast.Name) and node.id not in variables:
            raise ValueError(f"unknown name: {node.id}")
    return eval(compile(tree, "<safe>", "eval"), {"__builtins__": {}}, variables)


demo("safe_eval('cpu * 1.8 + 32', cpu=40)")
demo("safe_eval('-(a + b) // 2', a=5, b=3)")
demo("safe_eval('__import__(\"os\")')")          # Call -> rejected
demo("safe_eval('x.__class__', x=1)")           # Attribute -> rejected
demo("safe_eval('9 ** 9 ** 4').bit_length()")   # 20k bits; '9 ** 9 ** 9' would hang
note("Whitelist node types, reject everything else, and STILL cap sizes",
     "and time: a whitelist stops code injection, not resource exhaustion.",
     "Real calculators limit Pow exponents for exactly this reason.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_names_used(src: str) -> list[str]:
    """
    Return the sorted, de-duplicated names that `src` READS (ast.Load
    context), ignoring names it only assigns. Use a NodeVisitor or ast.walk.
    ex_names_used('y = x + z * x') -> ['x', 'z'].
    Edge: function call names count as reads: 'f(a)' -> ['a', 'f'].
    """
    todo()


def ex_count_calls(src: str) -> int:
    """
    Return how many function CALL expressions appear anywhere in the source
    (module mode). ex_count_calls('print(len(x)); y = f()') -> 3.
    Nested calls count individually. No calls -> 0.
    """
    todo()


def ex_double_ints(expr: str) -> str:
    """
    Return the source of `expr` with every integer constant doubled, using a
    NodeTransformer and ast.unparse. Booleans and floats stay unchanged
    (note: bool is a subclass of int, so check type(x) is int).
    ex_double_ints('a + 2 * 10') -> 'a + 4 * 20'.
    ex_double_ints('x == True') -> 'x == True'.
    """
    todo()


def ex_safe_eval_with_funcs(expr: str, funcs: dict, **variables):
    """
    Like safe_eval above but ALSO permit calls to functions whose names are
    keys of `funcs` (positional args only; no keywords, no attribute access).
    ex_safe_eval_with_funcs('max(a, 3) + 1', {'max': max}, a=2) -> 4.
    Calls to anything else raise ValueError: 'open("x")' -> ValueError.
    Hint: allow ast.Call only when node.func is an ast.Name in funcs and
    node.keywords == []; evaluate with {**variables, **funcs} as locals.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _raises_value_error(fn, *a, **kw):
    try:
        fn(*a, **kw)
        return False
    except ValueError:
        return True


check("names_used", ex_names_used, ["x", "z"], "y = x + z * x")
check("names_used: calls", ex_names_used, ["a", "f"], "f(a)")
check("count_calls", ex_count_calls, 3, "print(len(x)); y = f()")
check("count_calls: none", ex_count_calls, 0, "a = b + 1")
check("double_ints", ex_double_ints, "a + 4 * 20", "a + 2 * 10")
check("double_ints: bool untouched", ex_double_ints, "x == True", "x == True")
check("safe_eval_with_funcs", ex_safe_eval_with_funcs, 4, "max(a, 3) + 1", {"max": max}, a=2)
check("safe_eval_with_funcs: rejects open", _raises_value_error, True,
      ex_safe_eval_with_funcs, 'open("x")', {"max": max})

summary()
