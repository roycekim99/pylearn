"""
structured logs: one JSON object per line

Plain sentences are hard to filter once there are millions of them. You should
have done 14_stdlib_tour/05_logging.py. A JSON line lets you ask for every
failed call of one team without writing a regular expression.
"""

import io
import json
import logging
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A formatter that writes JSON
# ===========================================================================
section("1. A formatter that writes JSON")


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        line = {"level": record.levelname, "logger": record.name, "event": record.getMessage()}
        line.update(getattr(record, "fields", {}))
        if record.exc_info:
            line["error"] = self.formatException(record.exc_info).splitlines()[-1]
        return json.dumps(line)


def make_logger(name: str, stream) -> logging.Logger:
    handler = logging.StreamHandler(stream)
    handler.setFormatter(JsonFormatter())
    log = logging.getLogger(name)
    log.handlers[:] = [handler]
    log.setLevel(logging.INFO)
    log.propagate = False                 # do not also print through the root logger
    return log


log = make_logger("shop", sys.stdout)
log.info("order_saved", extra={"fields": {"order_id": 42, "ms": 12}})
log.debug("this is below INFO, so it is dropped")

# ===========================================================================
# 2. Logging an exception
# ===========================================================================
section("2. Logging an exception")

try:
    {}["missing"]
except KeyError:
    log.exception("lookup_failed", extra={"fields": {"key": "missing"}})
note("Never log passwords, API keys or the text of a customer's prompt.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_redact(fields: dict) -> dict:
    """
    Return a copy where the value of every key containing "key", "token" or
    "password" (any case) is "***".
    """
    todo()


def ex_log_call(log: logging.Logger, model: str, ms: int, ok: bool) -> None:
    """
    Log the event "model_call" with fields model and ms, at INFO when ok and
    at ERROR when not.
    """
    todo()


def ex_slow_events(lines: str, over_ms: int) -> list:
    """`lines` is JSON lines. Return the "event" of each with ms above over_ms."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def logged(ok):
    stream = io.StringIO()
    ex_log_call(make_logger("check", stream), "small", 5, ok)
    return json.loads(stream.getvalue())


check("redact", ex_redact, {"API_Key": "***", "user": "ada", "password": "***"},
      {"API_Key": "x", "user": "ada", "password": "y"})
check("log_call ok", lambda: logged(True),
      {"level": "INFO", "logger": "check", "event": "model_call", "model": "small", "ms": 5})
check("log_call failed", lambda: logged(False)["level"], "ERROR")
check("slow_events", ex_slow_events, ["b"],
      '{"event": "a", "ms": 3}\n{"event": "b", "ms": 90}\n{"event": "c"}\n', 50)
summary()
