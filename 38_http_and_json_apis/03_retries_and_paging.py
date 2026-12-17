"""
retries and paging: what real APIs make you do

A busy server answers 503 or 429, and a long list arrives one page at a time.
You should have done lesson 2. A client that handles both keeps working on the
day the customer's API is slow.
"""

import json
import time
from urllib.error import HTTPError
from urllib.request import ProxyHandler, build_opener

from local_api import start
from toolkit import section, note, demo, todo, check, summary, exercises_block

server, BASE = start()
http = build_opener(ProxyHandler({}))


def get(url):
    """(status, body) for any answer the server gives."""
    try:
        with http.open(url, timeout=2) as response:
            return response.status, json.load(response)
    except HTTPError as error:
        with error:
            return error.code, json.load(error)


# ===========================================================================
# 1. Retry, with a growing wait
# ===========================================================================
section("1. Retry, with a growing wait")

# Retry only what can succeed later: 429 and 5xx. A 404 will stay a 404.
# The wait doubles each time (exponential backoff). Real code starts near 1s.
for attempt in range(4):
    status, body = get(f"{BASE}/flaky?key=demo")
    print(f"  attempt {attempt + 1}: {status} {body}")
    if status not in (429, 500, 502, 503, 504):
        break
    time.sleep(0.01 * 2 ** attempt)
note("A Retry-After header, when the server sends one, beats your own guess.",
     "Retrying a POST can create the thing twice, so check the API allows it.")

# ===========================================================================
# 2. Cursor paging
# ===========================================================================
section("2. Cursor paging")

# Each page says where the next one starts. You stop when it says None.
cursor, songs = 0, []
while cursor is not None:
    status, page = get(f"{BASE}/songs?cursor={cursor}")
    songs += page["items"]
    cursor = page["next_cursor"]
demo("songs")

# A generator (Chapter 11) is a nice way to hide the paging from the caller.

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit. Use get(url).

def ex_backoff_delays(retries: int, base: float = 1.0, cap: float = 30.0) -> list:
    """
    The waits before each retry: base, 2*base, 4*base ... never above cap.
    ex_backoff_delays(4) -> [1.0, 2.0, 4.0, 8.0]
    """
    todo()


def ex_get_with_retry(url: str, tries: int = 3) -> tuple:
    """
    GET url up to `tries` times. Retry on 429 and 5xx. Return the last
    (status, body). No sleeping is needed against the local server.
    ex_get_with_retry(BASE + "/flaky?key=a") -> (200, {'attempt': 3})
    """
    todo()


def ex_all_items(base: str):
    """
    A generator that yields every song title from base + "/songs", page by page.
    list(ex_all_items(BASE)) -> ['intro', 'drift', 'static', 'harbor', 'outro']
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("backoff_delays", ex_backoff_delays, [1.0, 2.0, 4.0, 8.0], 4)
check("backoff_delays capped", ex_backoff_delays, [10.0, 20.0, 30.0], 3, 10.0)
check("get_with_retry", ex_get_with_retry, (200, {"attempt": 3}), BASE + "/flaky?key=a")
check("get_with_retry gives up", lambda: ex_get_with_retry(BASE + "/flaky?key=b", 2)[0], 503)
check("get_with_retry 404 once", lambda: ex_get_with_retry(BASE + "/nope")[0], 404)
check("all_items", lambda: list(ex_all_items(BASE)),
      ["intro", "drift", "static", "harbor", "outro"])
summary()
server.shutdown()
