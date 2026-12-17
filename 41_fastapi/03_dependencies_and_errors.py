"""
dependencies and errors: shared setup and clear refusals

Routes often need the same thing first, such as a checked API key. FastAPI
calls that a dependency. You should have done lessons 1 and 2. A gateway is
mostly this: check who is asking, then pass the request on or refuse it.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

fastapi = need("fastapi", "fastapi httpx")
testclient = need("fastapi.testclient", "fastapi httpx") if fastapi else None

TEAMS = {"key-red": "red", "key-blue": "blue"}     # fake keys, for the lesson

# ===========================================================================
# 1. The check, as a plain function
# ===========================================================================
section("1. The check, as a plain function")


def team_for(header: str | None) -> str | None:
    if not header or not header.startswith("Bearer "):
        return None
    return TEAMS.get(header.removeprefix("Bearer "))


demo("team_for('Bearer key-red')")
demo("team_for('key-red')")

# ===========================================================================
# 2. As a dependency
# ===========================================================================
section("2. As a dependency")


def build_app():
    app = fastapi.FastAPI()

    def current_team(authorization: str | None = fastapi.Header(default=None)) -> str:
        team = team_for(authorization)
        if team is None:
            # HTTPException stops the request with this status and message.
            raise fastapi.HTTPException(401, "unknown API key")
        return team

    @app.get("/me")
    def me(team: str = fastapi.Depends(current_team)):
        return {"team": team}

    return app


if testclient:
    http = testclient.TestClient(build_app())
    demo("http.get('/me', headers={'Authorization': 'Bearer key-blue'}).json()")
    demo("http.get('/me').status_code")
note("app.dependency_overrides lets a test swap a dependency for a fake one.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_allow(counts: dict, team: str, limit: int) -> bool:
    """
    Count this request in counts[team]. Return True while the count is at most
    `limit`, False after that.
    """
    todo()


def ex_status(header: str | None, counts: dict) -> int:
    """
    401 for an unknown key, 429 when ex_allow says no with a limit of 2,
    else 200. Use team_for and ex_allow. An unknown key is not counted.
    """
    todo()


def ex_build_app():
    """
    Return an app with GET /team/{name} giving {"name": name} for names found
    in TEAMS.values(), and a 404 HTTPException for any other name.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def sequence():
    counts = {}
    return [ex_allow(counts, "red", 2) for _ in range(3)] + [ex_allow(counts, "blue", 2)]


def statuses():
    counts = {}
    headers = [None, "Bearer key-red", "Bearer key-red", "Bearer key-red"]
    return [ex_status(h, counts) for h in headers]


def code(path):
    return testclient.TestClient(ex_build_app()).get(path).status_code


check("allow", sequence, [True, True, False, True])
check("status", statuses, [401, 200, 200, 429])
if testclient:
    check("team found", code, 200, "/team/red")
    check("team missing", code, 404, "/team/green")
else:
    skip("team route", "needs fastapi and httpx")
summary()
