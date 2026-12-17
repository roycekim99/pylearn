"""
httpx: the HTTP client, sync and async

httpx does what urllib did in Chapter 38 with far less typing, and it can be
awaited. You should have done lesson 1. Its MockTransport lets you test client
code with answers you write yourself, so tests need no network.
"""

import asyncio
import json

from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

httpx = need("httpx")


# A fake server: a function from a request to a response.
def fake_api(request):
    if request.url.path == "/models":
        return httpx.Response(200, json={"models": ["small", "large"]})
    if request.url.path == "/chat":
        prompt = json.loads(request.content)["prompt"]
        return httpx.Response(200, json={"reply": prompt.upper()})
    return httpx.Response(404, json={"error": "not found"})


def client():
    return httpx.Client(transport=httpx.MockTransport(fake_api), base_url="https://api.test")


def async_client():
    return httpx.AsyncClient(transport=httpx.MockTransport(fake_api), base_url="https://api.test")


# ===========================================================================
# 1. A client, a GET and a POST
# ===========================================================================
section("1. A client, a GET and a POST")

# Make one Client and reuse it: it keeps connections open between requests.
# Against a real server you would drop transport= and keep the rest.
if httpx:
    with client() as http:
        response = http.get("/models", params={"limit": 2})
        demo("response.status_code")
        demo("str(response.url)")
        demo("response.json()")
        demo("http.post('/chat', json={'prompt': 'hi'}).json()")

# ===========================================================================
# 2. Errors are not raised until you ask
# ===========================================================================
section("2. Errors are not raised until you ask")

# Unlike urllib, a 404 comes back as a normal response.
if httpx:
    with client() as http:
        missing = http.get("/nope")
        demo("missing.status_code")
        demo("missing.is_success")
        demo("missing.raise_for_status()")   # this raises HTTPStatusError
note("httpx has a 5 second timeout by default. Set timeout= for slow model calls.")

# ===========================================================================
# 3. The async client
# ===========================================================================
section("3. The async client")


async def ask_two():
    async with async_client() as http:
        answers = await asyncio.gather(http.post("/chat", json={"prompt": "a"}),
                                       http.post("/chat", json={"prompt": "b"}))
    return [a.json()["reply"] for a in answers]


if httpx:
    demo("asyncio.run(ask_two())")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_should_retry(status: int) -> bool:
    """True for 408, 429 and any 5xx status."""
    todo()


def ex_headers(key: str) -> dict:
    """Return {"Authorization": "Bearer KEY", "Accept": "application/json"}."""
    todo()


def ex_models(http) -> list:
    """GET /models with the httpx client `http` and return the list of names."""
    todo()


async def ex_chat_all(http, prompts: list) -> list:
    """
    POST {"prompt": p} to /chat for every prompt at the same time with the
    AsyncClient `http`. Return the replies in order. Raise on an error status.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def models():
    with client() as http:
        return ex_models(http)


def chat_all():
    async def main():
        async with async_client() as http:
            return await ex_chat_all(http, ["x", "y"])
    return asyncio.run(main())


check("should_retry", lambda: [ex_should_retry(s) for s in (200, 404, 408, 429, 502)],
      [False, False, True, True, True])
check("headers", ex_headers,
      {"Authorization": "Bearer k1", "Accept": "application/json"}, "k1")
if httpx:
    check("models", models, ["small", "large"])
    check("chat_all", chat_all, ["X", "Y"])
else:
    skip("models, chat_all", "need httpx")
summary()
