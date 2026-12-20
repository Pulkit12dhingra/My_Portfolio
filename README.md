# Portfolio

A personal portfolio website built with Django, HTML, and CSS. The Django project is configured in `mysite/`, with separate apps for personal pages, blog posts, projects, and papers.

The original deployment link and project screenshots may be out of date. The application now targets Python 3.12 and Django 5.2 LTS. The Django 1.9/Python 3.7 stack was incompatible with current Python runtimes and has been upgraded.

## Project layout

- `mysite/` — Django project settings, URL configuration, and WSGI entry point.
- `personal/` — portfolio home and contact pages.
- `blog/` — blog post models and pages.
- `projects/` — project listing models and pages.
- `papers/` — paper listing models and pages.
- `manage.py` — Django management entry point.
- `requirements.txt` — pinned Python dependencies.
- `Procfile` — Gunicorn process declaration used by the original deployment setup.

## Requirements

Use Python 3.12.7 and the pinned dependencies in `requirements.txt` (Django 5.2.20 and WhiteNoise 6.12.0).

Install the declared dependencies in an isolated environment:

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt
```

## Configuration

The application no longer relies on a secret key committed in source control.

Set a stable secret key in your environment before starting a deployment:

```sh
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(50))')"
```

For local development, debugging is disabled by default. Enable it only when needed:

```sh
export DJANGO_DEBUG=true
export DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
```

For production, leave `DJANGO_DEBUG` unset or set it to `false`, provide `DJANGO_SECRET_KEY` through the hosting provider's environment configuration, and set `DJANGO_ALLOWED_HOSTS` to the actual comma-separated hostnames serving the site. Do not commit secrets or an environment file.

The fallback secret generated when `DJANGO_SECRET_KEY` is absent is suitable only for local use; it changes when the process restarts. Configure a persistent secret in every deployed environment.

## Run locally

After installing dependencies and setting the environment variables:

```sh
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in a browser. The project uses SQLite by default and expects its database at `db.sqlite3`.

## Tests

Run the settings regression tests and the Django application tests:

```sh
uv run --python .venv/bin/python -m unittest discover -s tests -v
uv run --python .venv/bin/python manage.py test
```

The Django suite covers the home/contact pages and list/detail pages for blog posts, projects, and papers. Tests use an isolated in-memory SQLite database.

## Deployment security note

The previously committed Django secret key must be considered exposed. Rotate it in the hosting provider's environment configuration before using the deployment again, and review any other places where that key may have been copied. Changing the source code does not revoke the old key. Do not enable debug mode in production.
