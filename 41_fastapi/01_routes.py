"""
routes: a URL and a function

A route says "for this method and path, run this function". You should know
decorators exist (Chapter 12) and HTTP methods (Chapter 38). The type hints
on the function are what FastAPI uses to read the request.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

fastapi = need("fastapi", "fastapi httpx")
testclient = need("fastapi.testclient", "fastapi httpx") if fastapi else None

# ===========================================================================
# 1. The idea, without the package
# ===========================================================================
section("1. The idea, without the package")

# A decorator can record which function serves which request.
ROUTES = {}


def route(method: str, path: str):
    def register(function):
        ROUTES[(method, path)] = function
        return function
    return register


@route("GET", "/health")
def health():
    return {"ok": True}


demo("ROUTES[('GET', '/health')]()")

# ===========================================================================
# 2. The same thing in FastAPI
# ===========================================================================
section("2. The same thing in FastAPI")


def build_app():
    app = fastapi.FastAPI()

    @app.get("/health")
    def health():
        return {"ok": True}

    # {item_id} is a path parameter. The int hint converts and checks it.
    @app.get("/items/{item_id}")
    def item(item_id: int, verbose: bool = False):     # verbose is ?verbose=true
        return {"id": item_id, "verbose": verbose}

    return app


if testclient:
    http = testclient.TestClient(build_app())
    demo("http.get('/health').json()")
    demo("http.get('/items/7?verbose=yes').json()")
    demo("http.get('/items/seven').status_code")       # 422, you wrote no check
    demo("sorted(http.get('/openapi.json').json()['paths'])")
note("A served app shows clickable docs of these routes at /docs.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_dispatch(method: str, path: str) -> tuple:
    """
    Use ROUTES. Return (200, result of the function) when (method, path) is
    there, (405, None) when only the path is there with another method, and
    (404, None) otherwise.
    """
    todo()


def ex_page(items: list, skip_count: int, limit: int) -> list:
    """Return `limit` items after skipping `skip_count`."""
    todo()


def ex_build_app():
    """
    Return a FastAPI app with GET /square/{n} giving {"square": n*n} for an int
    n, and GET /hello with a query `name` (default "world") giving
    {"hello": name}.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def ask(path):
    response = testclient.TestClient(ex_build_app()).get(path)
    return response.status_code, response.json()


check("dispatch 200", ex_dispatch, (200, {"ok": True}), "GET", "/health")
check("dispatch 405", ex_dispatch, (405, None), "POST", "/health")
check("dispatch 404", ex_dispatch, (404, None), "GET", "/nope")
check("page", ex_page, [3, 4], [1, 2, 3, 4, 5], 2, 2)
if testclient:
    check("square", ask, (200, {"square": 49}), "/square/7")
    check("square rejects text", lambda: ask("/square/x")[0], 422)
    check("hello default", ask, (200, {"hello": "world"}), "/hello")
else:
    skip("square, hello", "need fastapi and httpx")
summary()
