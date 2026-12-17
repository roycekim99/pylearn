"""
pydantic models: checking what comes in

A pydantic model is a class that lists the fields you expect and their types.
You should have done lesson 1 and seen dataclasses (Chapter 09). Bad input is
refused at the door, so the rest of your code can trust what it gets.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

fastapi = need("fastapi", "fastapi httpx")
pydantic = need("pydantic", "fastapi") if fastapi else None
testclient = need("fastapi.testclient", "fastapi httpx") if fastapi else None

# ===========================================================================
# 1. Checking by hand
# ===========================================================================
section("1. Checking by hand")


def problems_in(body: dict) -> list:
    found = []
    if not isinstance(body.get("prompt"), str) or not body["prompt"]:
        found.append("prompt must be a non-empty string")
    if not isinstance(body.get("max_tokens", 100), int):
        found.append("max_tokens must be an integer")
    return found


demo("problems_in({'prompt': 'hi'})")
demo("problems_in({'max_tokens': 'lots'})")
note("This grows with every field. A model writes it for you.")

# ===========================================================================
# 2. The same rules as a model
# ===========================================================================
section("2. The same rules as a model")

if pydantic:
    class Ask(pydantic.BaseModel):
        prompt: str = pydantic.Field(min_length=1)
        max_tokens: int = pydantic.Field(default=100, ge=1, le=4000)

    demo("Ask(prompt='hi')")
    demo("Ask(prompt='hi', max_tokens='20')")   # "20" is converted to 20
    demo("Ask(prompt='', max_tokens=0)")        # both problems reported

# ===========================================================================
# 3. A request body in a route
# ===========================================================================
section("3. A request body in a route")

# A parameter typed with a model is read from the JSON body.
if testclient:
    app = fastapi.FastAPI()

    @app.post("/ask", status_code=201)
    def ask(body: Ask):
        return {"words": len(body.prompt.split()), "limit": body.max_tokens}

    http = testclient.TestClient(app)
    demo("http.post('/ask', json={'prompt': 'two words'}).json()")
    bad = http.post("/ask", json={})
    demo("bad.status_code")
    demo("bad.json()['detail'][0]['loc']")      # which field was wrong

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_missing_fields(body: dict, required: list) -> list:
    """Return the names in `required` that are not keys of body, in order."""
    todo()


def ex_clamp_tokens(value, limit: int = 4000) -> int:
    """
    Turn `value` into an int between 1 and limit. None means 100.
    ex_clamp_tokens("9000") -> 4000
    """
    todo()


def ex_user_model():
    """
    Return a pydantic model class with `name` (str, at least 2 characters),
    `age` (int, 0 or more) and `tags` (list of str, default empty).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def valid(**fields):
    try:
        ex_user_model()(**fields)
    except pydantic.ValidationError:
        return False
    return True


check("missing_fields", ex_missing_fields, ["b", "c"], {"a": 1}, ["a", "b", "c"])
check("clamp_tokens", lambda: [ex_clamp_tokens(v) for v in (None, "9000", 0, 7)],
      [100, 4000, 1, 7])
if pydantic:
    check("user valid", lambda: valid(name="Ada", age=36), True)
    check("user short name", lambda: valid(name="A", age=36), False)
    check("user negative age", lambda: valid(name="Ada", age=-1), False)
    check("user tags default", lambda: ex_user_model()(name="Bo", age=1).tags, [])
else:
    skip("user model", "needs fastapi (which brings pydantic)")
summary()
