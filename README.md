# Django Website

Django project managed with [uv](https://docs.astral.sh/uv/) and run with Docker Compose.

## Layout

```
.
├── src/                # Django project root (manage.py lives here)
│   └── config/         # Project settings, URLs, WSGI/ASGI
├── Dockerfile
├── compose.yaml        # web (Django) + db (Postgres)
├── pyproject.toml      # Dependencies (managed by uv)
└── uv.lock
```

## Run with Docker

```bash
cp .env.example .env
docker compose up --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

Site: http://localhost:8000

## Run locally (without Docker)

With no `POSTGRES_DB` set, Django falls back to SQLite.

```bash
uv sync
cd src
uv run python manage.py migrate
uv run python manage.py runserver
```

## Adding dependencies

```bash
uv add <package>
docker compose up --build   # rebuild the image
```
