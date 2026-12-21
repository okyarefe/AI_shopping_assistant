# Backend

FastAPI service for the AI shopping assistant. See the [project README](../README.md) for the architecture.

## Requirements

- Python 3.12
- [uv](https://docs.astral.sh/uv/)

## Setup

Run from this directory:

```bash
uv sync
cp .env.example .env
```

## Configuration

Settings are read from environment variables, and from `backend/.env` if it exists. Real environment variables take priority over `.env`. Each service keeps its own `.env`, so backend secrets never share a file with the frontend.

| Variable | Default | Description |
|---|---|---|
| `APP_NAME` | `AI Shopping Assistant` | Name shown in the API docs |
| `ENVIRONMENT` | `local` | One of `local`, `test`, `production` |
| `DATABASE_URL` | required | PostgreSQL connection URL, e.g. `postgresql+psycopg://shop:shop@localhost:5432/shop` |

## Run the dev server

```bash
uv run fastapi dev
```

The API runs at http://127.0.0.1:8000, and the interactive docs are at http://127.0.0.1:8000/docs.

## Tests and code quality

```bash
uv run pytest            # run tests
uv run ruff format .     # format code
uv run ruff check .      # lint
```

CI runs all three on every pull request.
