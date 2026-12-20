# Portfolio

A personal portfolio website built with Django, HTML, and CSS. The Django project is configured in `mysite/`, with separate apps for personal pages, blog posts, projects, and papers.

The original deployment link and project screenshots may be out of date. The repository currently declares Python 3.7.10 in `runtime.txt` and pins Django 1.9 in `requirements.txt`; this is a legacy dependency stack and should be treated as such.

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

Use the Python version declared in `runtime.txt` (Python 3.7.10) with the dependencies in `requirements.txt`. Django 1.9 is end-of-life and is not compatible with all newer Python versions. A dependency/framework upgrade should be planned and tested separately rather than silently changing versions as part of setup.

Install the declared dependencies in an isolated environment:

```sh
python3.7 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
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

The security-settings regression tests use only the Python standard library and can be run independently of the legacy Django runtime:

```sh
python -m unittest discover -s tests -v
```

The original Django test command is:

```sh
python manage.py test
```

The existing Django 1.9 dependency may fail on newer Python versions before the application test suite starts. Resolve that compatibility issue as part of a separately scoped framework upgrade; do not interpret a test-runner startup failure as a passing application test suite.

## Deployment security note

The previously committed Django secret key must be considered exposed. Rotate it in the hosting provider's environment configuration before using the deployment again, and review any other places where that key may have been copied. Changing the source code does not revoke the old key. Do not enable debug mode in production.
