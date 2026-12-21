# Backend

FastAPI service for the AI shopping assistant. See the [project README](../README.md) for the architecture.

## Requirements

- Python 3.12
- [uv](https://docs.astral.sh/uv/)

## Setup

Run from this directory:

```bash
uv sync
```

## Run the dev server

```bash
uv run fastapi dev src/backend/app/__init__.py
```

The API runs at http://127.0.0.1:8000, and the interactive docs are at http://127.0.0.1:8000/docs.

## Tests and code quality

```bash
uv run pytest            # run tests
uv run ruff format .     # format code
uv run ruff check .      # lint
```

CI runs all three on every pull request.
