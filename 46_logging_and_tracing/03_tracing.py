"""
tracing: spans with OpenTelemetry

A span is one timed step with a name and some attributes. Spans nest, and the
tree of them is a trace. You should have done lessons 1 and 2 and seen `with`
(Chapter 12). A trace shows which step made a request slow.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

trace_sdk = need("opentelemetry.sdk.trace", "opentelemetry-sdk")
if trace_sdk:
    export = need("opentelemetry.sdk.trace.export", "opentelemetry-sdk")
    memory = need("opentelemetry.sdk.trace.export.in_memory_span_exporter", "opentelemetry-sdk")


def new_tracer():
    """A tracer that keeps finished spans in memory, plus that memory."""
    spans = memory.InMemorySpanExporter()
    provider = trace_sdk.TracerProvider()
    provider.add_span_processor(export.SimpleSpanProcessor(spans))
    return provider.get_tracer("lesson"), spans


# ===========================================================================
# 1. Spans inside spans
# ===========================================================================
section("1. Spans inside spans")

if trace_sdk:
    tracer, finished = new_tracer()
    with tracer.start_as_current_span("request") as request:
        request.set_attribute("http.route", "/ask")
        with tracer.start_as_current_span("search"):
            pass
        with tracer.start_as_current_span("model_call") as call:
            call.set_attribute("tokens", 120)
    for span in finished.get_finished_spans():      # children finish first
        parent = span.parent.span_id if span.parent else None
        print(f"  {span.name:<11} child={parent is not None}  {dict(span.attributes)}")
note("In a real service the exporter sends spans to a collector instead.")

# ===========================================================================
# 2. Errors are recorded on the span
# ===========================================================================
section("2. Errors are recorded on the span")

if trace_sdk:
    tracer, finished = new_tracer()
    try:
        with tracer.start_as_current_span("charge"):
            raise ValueError("card declined")
    except ValueError:
        pass
    failed = finished.get_finished_spans()[0]
    demo("failed.status.status_code.name")
    demo("failed.events[0].name")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.
# A "span" in the first two is a dict: {"name": str, "parent": str|None, "ms": int}

def ex_slowest_child(spans: list, parent: str) -> str:
    """Return the name of the longest span whose parent is `parent`."""
    todo()


def ex_self_time(spans: list, name: str) -> int:
    """ms of the span `name` minus the ms of its direct children."""
    todo()


def ex_traced(tracer, name: str, function):
    """
    Run function() inside a span called `name` with the attribute "ok" set to
    True, and return its result.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

SPANS = [{"name": "request", "parent": None, "ms": 100},
         {"name": "search", "parent": "request", "ms": 20},
         {"name": "model", "parent": "request", "ms": 70}]


def traced():
    tracer, spans = new_tracer()
    result = ex_traced(tracer, "step", lambda: 5)
    span = spans.get_finished_spans()[0]
    return result, span.name, span.attributes["ok"]


check("slowest_child", ex_slowest_child, "model", SPANS, "request")
check("self_time", ex_self_time, 10, SPANS, "request")
if trace_sdk:
    check("traced", traced, (5, "step", True))
else:
    skip("traced", "needs opentelemetry-sdk")
summary()
