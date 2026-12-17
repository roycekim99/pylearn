# FastAPI

FastAPI turns typed Python functions into a web service. You write the types,
and it checks incoming requests, converts them and writes the API docs. The
LLM gateway in the FDE course is a FastAPI service.

Goals:
- write routes with path, query and body parameters
- validate input with pydantic models and answer errors properly
- share setup between routes with dependencies, and test without a server

Read in order: `01_routes.py`, `02_models_and_validation.py`,
`03_dependencies_and_errors.py`.

Feeds: FDE roadmap goal 11 (LLM gateway, FDE course chapter 11).

Install (httpx is what the test client uses):

    python3 -m pip install fastapi httpx

Without them the lessons still run and say which checks were skipped. The test
client calls your app inside the same program, so no port is opened. To serve
an app for real you would also install `uvicorn` and run
`uvicorn main:app --reload`.
