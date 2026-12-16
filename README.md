# Prayer Tracker

Django REST Framework backend for tracking daily prayers and missed prayers.

## Local setup

Install [uv](https://docs.astral.sh/uv/) and use Python 3.13 or later. Run these commands from the directory containing `manage.py`.

```sh
uv venv --python 3.13
uv pip install Django djangorestframework python-dotenv requests
.venv/bin/python - <<'PY'
from pathlib import Path
from secrets import token_urlsafe

with Path(".env").open("x") as env:
    env.write(Path(".env.example").read_text().replace("SECRET_KEY=", "SECRET_KEY=" + token_urlsafe(64)))
PY
.venv/bin/python manage.py migrate
.venv/bin/python manage.py check
.venv/bin/python manage.py runserver
```

The setup creates a local `.env` with a random key. If you already have one, skip the Python block and compare your settings with `.env.example`. The block refuses to overwrite an existing file.

Open [Django admin](http://127.0.0.1:8000/admin/) after running `.venv/bin/python manage.py createsuperuser`.

## Configuration

Environment variables take precedence over `.env`.

- `SECRET_KEY` is required. Use a separate random key for each environment. Replace any key previously committed to Git.
- `DEBUG` defaults to false. The example enables it for local development.
- `ALLOWED_HOSTS` accepts comma-separated hostnames without ports. Empty entries and surrounding spaces are ignored.

## Existing checkouts

Back up your local `db.sqlite3` outside the repository before updating from a revision that tracked the database. Git may remove the tracked copy or block the update if you have local changes. Restore your own database after updating, then run migrations. Keep the database, bytecode, virtual environment and secrets out of Git.
