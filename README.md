# Tech-Kative Girl LMS

Digital skills learning for young women in Ghana, designed to work on any phone: web/PWA (offline), SMS, USSD
and voice/IVR. **Status: in development (prompts P0–P1 of P0–P18). Not open for enrolment.**

- Build plan: [`docs/build-prompts.md`](docs/build-prompts.md)
- Architecture: [`docs/ADR-001-architecture.md`](docs/ADR-001-architecture.md)
- Rules for contributors and Claude Code: [`CLAUDE.md`](CLAUDE.md)
- Build the next prompt: [`docs/HOW-TO-BUILD.md`](docs/HOW-TO-BUILD.md)
- Component gallery (when running): <http://localhost:8080/ui/gallery>

> This repository previously held the Tech-Kative AI-Readiness Diagnostic (Streamlit). That code remains in git
> history at commit `fd49bc0`.

## Run the stack

Requires Docker with Compose v2.

```bash
cp .env.example .env    # then set DJANGO_SECRET_KEY and POSTGRES_PASSWORD
docker compose up --build
```

Open <http://localhost:8080>. Services: `web` (Django + Gunicorn), `db` (PostgreSQL 16), `redis`, `worker`
(Celery) and `nginx`. The `web` container runs migrations and collects static files on start.
`/healthz` checks the database.

## Run the tests

Tests run on your machine against the Compose database.

```bash
docker compose -f docker-compose.yml -f docker-compose.ci.yml up -d db
python3.12 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
python -m playwright install chromium
set -a; . ./.env; set +a
POSTGRES_HOST=localhost pytest
```

To run the browser and axe tests through Nginx against the full stack:

```bash
E2E_BASE_URL=http://localhost:8080 pytest tests/e2e
```

CI (`.github/workflows/ci.yml`) builds the containers, starts the stack, checks the lock file, and runs both test
passes on every push.

## Configuration

- Environment: `.env` (see `.env.example`). Never commit `.env`.
- Assumptions: every ASSUMPTION/PROXY value (languages, USSD limits, page-weight budget, cost cap, ...) lives in
  [`config/assumptions.yaml`](config/assumptions.yaml) and is available as `settings.ASSUMPTIONS`.

## Updating dependencies

1. Edit the exact pins in `requirements.txt` (runtime) or `requirements-dev.txt` (tests).
2. Regenerate `requirements-lock.txt` in a clean container that uses the same base image as `docker/Dockerfile`:

```bash
docker run --rm -v "$PWD/requirements.txt:/r.txt:ro" python:3.12.16-slim sh -c \
  "pip install -q -r /r.txt && pip freeze --exclude pip --exclude setuptools --exclude wheel"
```

3. Replace everything below the two `#` header lines of `requirements-lock.txt` with that output, then rebuild
   (`docker compose build`). CI fails if the lock and the built container disagree.
