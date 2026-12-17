"""
requests: GET, POST and status codes with urllib

An HTTP request is a method, a URL, some headers and sometimes a body. The
answer is a status code, headers and a body. You should have done lesson 1.
Reading the status code first is what keeps a client from treating an error
page as data.
"""

import json
from urllib.error import HTTPError
from urllib.parse import urlencode, urlsplit
from urllib.request import ProxyHandler, Request, build_opener

from local_api import start
from toolkit import section, note, demo, todo, check, summary, exercises_block

server, BASE = start()
http = build_opener(ProxyHandler({}))     # go straight to 127.0.0.1, no proxy

# ===========================================================================
# 1. The parts of a URL
# ===========================================================================
section("1. The parts of a URL")

url = urlsplit("https://api.example.com:8443/v1/songs?cursor=2&tag=lo-fi")
demo("url.hostname")
demo("url.port")
demo("url.path")
demo("url.query")
# Never build a query string with +. urlencode escapes spaces and & for you.
demo("urlencode({'q': 'rock & roll', 'limit': 5})")

# ===========================================================================
# 2. GET
# ===========================================================================
section("2. GET")

# Always pass a timeout. Without one, a silent server can hang you forever.
with http.open(f"{BASE}/health", timeout=2) as response:
    status = response.status
    content_type = response.headers["Content-Type"]
    body = json.load(response)
demo("status")
demo("content_type")
demo("body")

# ===========================================================================
# 3. POST with a JSON body
# ===========================================================================
section("3. POST with a JSON body")

request = Request(f"{BASE}/songs", method="POST",
                  data=json.dumps({"title": "tide"}).encode(),     # bytes, not str
                  headers={"Content-Type": "application/json"})
with http.open(request, timeout=2) as response:
    created_status, created = response.status, json.load(response)
demo("created_status")                    # 201 means "created"
demo("created")

# ===========================================================================
# 4. 4xx and 5xx raise HTTPError
# ===========================================================================
section("4. 4xx and 5xx raise HTTPError")

# 2xx worked. 4xx: your request is wrong. 5xx: the server failed.
try:
    http.open(f"{BASE}/nope", timeout=2)
except HTTPError as error:
    with error:
        print(f"  got {error.code}, body says {json.load(error)}")
note("401 who are you, 403 not allowed, 404 not there, 422 bad fields, 429 slow down.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit. Use `http.open`.

def ex_kind(status: int) -> str:
    """
    Return "ok" for 2xx, "client error" for 4xx, "server error" for 5xx and
    "other" for anything else.
    ex_kind(201) -> 'ok'
    """
    todo()


def ex_get_json(url: str) -> tuple:
    """
    GET `url` and return (status, decoded body). Do the same for 4xx and 5xx
    answers: return them, do not raise.
    ex_get_json(BASE + "/health") -> (200, {'ok': True})
    Hint: an HTTPError has .code and can be read like a response.
    """
    todo()


def ex_create_song(base: str, title: str) -> int:
    """
    POST {"title": title} as JSON to base + "/songs" and return the new id.
    ex_create_song(BASE, "tide") -> 7
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("kind", lambda: [ex_kind(s) for s in (200, 201, 404, 503, 302)],
      ["ok", "ok", "client error", "server error", "other"])
check("get_json ok", ex_get_json, (200, {"ok": True}), BASE + "/health")
check("get_json 404", ex_get_json, (404, {"error": "not found"}), BASE + "/nope")
check("create_song", ex_create_song, 7, BASE, "tide")
summary()
server.shutdown()
