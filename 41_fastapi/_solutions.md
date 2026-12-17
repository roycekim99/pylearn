# Solutions

## 01_routes.py
```python
def ex_dispatch(method, path):
    if (method, path) in ROUTES:
        return 200, ROUTES[(method, path)]()
    return (405 if any(p == path for _, p in ROUTES) else 404), None


def ex_page(items, skip_count, limit):
    return items[skip_count:skip_count + limit]


def ex_build_app():
    app = fastapi.FastAPI()

    @app.get("/square/{n}")
    def square(n: int):
        return {"square": n * n}

    @app.get("/hello")
    def hello(name: str = "world"):
        return {"hello": name}

    return app
```

## 02_models_and_validation.py
```python
def ex_missing_fields(body, required):
    return [name for name in required if name not in body]


def ex_clamp_tokens(value, limit=4000):
    return 100 if value is None else max(1, min(int(value), limit))


def ex_user_model():
    class User(pydantic.BaseModel):
        name: str = pydantic.Field(min_length=2)
        age: int = pydantic.Field(ge=0)
        tags: list[str] = []

    return User
```

## 03_dependencies_and_errors.py
```python
def ex_allow(counts, team, limit):
    counts[team] = counts.get(team, 0) + 1
    return counts[team] <= limit


def ex_status(header, counts):
    team = team_for(header)
    if team is None:
        return 401
    return 200 if ex_allow(counts, team, 2) else 429


def ex_build_app():
    app = fastapi.FastAPI()

    @app.get("/team/{name}")
    def team(name: str):
        if name not in TEAMS.values():
            raise fastapi.HTTPException(404, "no such team")
        return {"name": name}

    return app
```
