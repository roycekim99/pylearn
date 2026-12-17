# Solutions

## 01_structured_logs.py
```python
def ex_redact(fields):
    secret = ("key", "token", "password")
    return {k: "***" if any(s in k.lower() for s in secret) else v for k, v in fields.items()}


def ex_log_call(log, model, ms, ok):
    log.log(logging.INFO if ok else logging.ERROR, "model_call",
            extra={"fields": {"model": model, "ms": ms}})


def ex_slow_events(lines, over_ms):
    rows = map(json.loads, lines.splitlines())
    return [row["event"] for row in rows if row.get("ms", 0) > over_ms]
```

## 02_request_context.py
```python
async def ex_with_id(name, work):
    token = request_id.set(name)
    try:
        return await work()
    finally:
        request_id.reset(token)


def ex_timed(function, clock=time.perf_counter):
    started = clock()
    result = function()
    return result, clock() - started
```

## 03_tracing.py
```python
def ex_slowest_child(spans, parent):
    return max((s for s in spans if s["parent"] == parent), key=lambda s: s["ms"])["name"]


def ex_self_time(spans, name):
    own = next(s["ms"] for s in spans if s["name"] == name)
    return own - sum(s["ms"] for s in spans if s["parent"] == name)


def ex_traced(tracer, name, function):
    with tracer.start_as_current_span(name) as span:
        span.set_attribute("ok", True)
        return function()
```
