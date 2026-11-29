# CLAUDE.md: Tech-Kative Girl LMS

The build plan is `docs/build-prompts.md` (prompts P0–P18). Run them in order, one per branch, and commit only
when a prompt's acceptance criteria pass.

## Global rules (non-negotiable)

You are building the Tech-Kative Girl LMS in this repository. Non-negotiable rules:

1. No fabrication: never invent learner data, outcomes, numbers, dates, job listings or quotes. Unknown stays
   unknown and is shown as a gap. Seed/demo content is marked SAMPLE. AI features (off in the MVP) may only
   explain and quiz from lesson content and must say "I don't know" otherwise.
2. Inclusive by default: every learner-facing feature must work with a screen reader (TalkBack/NVDA), at 200%
   zoom, on a low-end Android over a throttled 3G profile, and must have a voice/SMS/USSD path or a documented
   reason why not. Semi-literate learners must be able to complete core tasks by listening and pressing keys.
3. Accessibility target: WCAG 2.2 Level AA. No CAPTCHAs or memory tests at login (2.2 Accessible Authentication).
4. Safeguarding ("Talk Safe"): no private contact details exchanged between mentors and learners; all mentor
   contact via the platform and logged; reporting on every channel (SMS keyword SAFE, USSD option 4, IVR key 9,
   web "Report" button). Pilot enrols adults 18-35 only.
5. Privacy (Ghana Data Protection Act 2012, Act 843): collect the minimum; store accommodation preferences, never
   diagnoses; encrypt sensitive fields; no personal data in SMS/USSD bodies; analytics use one-way hashes;
   subgroup statistics with fewer than 10 learners are withheld ("too few to report").
6. Every AI or speech feature has a no-AI fallback and a cost log. Every phone-channel message has a cost log.
7. Configuration values marked ASSUMPTION live in config/assumptions.yaml with a comment naming the source or
   "assumption", never hard-coded in views.
8. Tests must pass (pytest + axe-core + Playwright) before every commit; one feature per commit; update
   CHANGELOG.md and docs/ when behaviour changes.

## File map

```
techkative_lms/         Django project: settings.py, settings_test.py, urls.py, celery.py, wsgi/asgi
core/                   Core app: assumptions loader, home + /healthz views, Celery smoke task
accounts/               Custom User model (AUTH_USER_MODEL = accounts.User); roles and phone/PIN login come in P2
talk_ui/                Talk UI design system (P1): template tags ({% load talk_ui %}: tk_button, tk_field,
                        tk_menu_item, tk_audio, tk_icon, tk_display_prefs), components.py registry,
                        display preferences (large text / high contrast), /ui/gallery, /ui/display
templates/base.html     Base layout: skip link, header, <main id="main">, footer
static/                 CSS and images (keep first-load weight within page_weight_budget_kb)
config/assumptions.yaml Every ASSUMPTION/PROXY value -> settings.ASSUMPTIONS
docker/                 Dockerfile, entrypoint.sh, nginx.conf
docker-compose.yml      web, db, redis, worker, nginx  (docker-compose.ci.yml publishes the db port for CI)
tests/                  pytest unit tests (tests/ui = Talk UI); tests/e2e = Playwright + axe-core
docs/                   build-prompts.md (the plan), ADR-*.md, personas.md (PROXY), a11y-checklist.md, ...
.github/workflows/ci.yml  Builds containers, runs pytest + Playwright + axe on every push
```

## Working here

- Run tests: `pytest` (needs Postgres; see README). Browser tests use `live_server`. Set `E2E_BASE_URL` to test
  through Nginx instead.
- A new assumption key goes into `config/assumptions.yaml` (with its source comment) and into `REQUIRED_KEYS` in
  `core/assumptions.py`, in the same commit.
- Dependencies are pinned exactly. If you change `requirements.txt`, regenerate `requirements-lock.txt` from the
  container (README, "Updating dependencies"). CI fails if the lock doesn't match.
- Build learner-facing UI from Talk UI tags, not raw HTML. A new component must be added to
  `talk_ui/components.py`, get a demo in `talk_ui/templates/talk_ui/gallery/<slug>.html`, and get a row in
  `docs/a11y-checklist.md` (tests enforce this). Leave the checklist result cells blank for a human tester.
