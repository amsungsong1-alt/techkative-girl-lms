# Changelog

All notable changes to the Tech-Kative Girl LMS. Each prompt from `docs/build-prompts.md` gets an entry.

## [Unreleased]

### P0 · Project setup and architecture record
- Replaced the Tech-Kative AI-Readiness Diagnostic (Streamlit) with a new Django 5.2 project, `techkative_lms`.
  The old app remains in git history at `fd49bc0`.
- Docker Compose stack: web (Gunicorn), db (PostgreSQL 16.16), redis (7.4.12), worker (Celery 5.7), nginx (1.28.3).
  Image tags and Python dependencies are pinned exactly; `requirements-lock.txt` is generated from the container.
- `config/assumptions.yaml` is loaded at startup into `settings.ASSUMPTIONS`. Startup fails on a missing key.
- Semantic, accessible home page (skip link, landmarks, one `h1`, visible focus, reflows at 320 px).
- `/healthz` endpoint checking the database.
- Tests: assumptions keys, home page structure, Celery task, Playwright + axe-core (WCAG 2.2 AA tags) at normal
  and 200% zoom, keyboard skip link, and a negative test proving axe catches violations.
- GitHub Actions CI: builds containers, starts the stack, checks the lock file and migrations, and runs the tests
  against Django's live server and through Nginx.
- Docs: `docs/ADR-001-architecture.md`, `docs/build-prompts.md`, `CLAUDE.md`.
