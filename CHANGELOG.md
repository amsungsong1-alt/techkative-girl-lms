# Changelog

All notable changes to the Tech-Kative Girl LMS. Each prompt from `docs/build-prompts.md` gets an entry.

## [Unreleased]

### P1 · Accessible design system ("Talk UI")
- New `talk_ui` app with template tags: `tk_button`, `tk_field` (visible labels, help and error text linked by
  `aria-describedby`, `aria-invalid`, fieldset/legend for groups), `tk_menu_item` (icon + text), `tk_audio`
  (play/pause, back 10 s, 0.75x/1x/1.25x, transcript toggle, native-controls fallback without JavaScript),
  `tk_icon` (decorative only) and `tk_display_prefs`.
- Large-text and high-contrast modes stored on the user's profile (`DisplayPreferences`), or in the session before
  sign-up. Settings page at `/ui/display`, linked from every footer. `prefers-contrast: more` and
  `prefers-reduced-motion` are respected.
- `/ui/gallery` lists every component with accessibility notes and the personas it serves.
- `docs/personas.md` (PROXY) and `docs/a11y-checklist.md` (one TalkBack + NVDA row per component; results blank
  for human testers).
- Custom user model `accounts.User`, added now so P2 can extend it. **Breaking for local databases created under
  P0:** run `docker compose down -v` once before `docker compose up --build`.
- Tests: 39 unit tests plus browser tests for axe in default/large-text/high-contrast/both modes and at 200% zoom,
  touch-target sizes, decorative icons, audio controls, no-JavaScript fallback, transcript toggle and keyboard
  focus visibility.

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
