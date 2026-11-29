# ADR-001: Architecture for the Tech-Kative Girl LMS

- **Status:** Accepted for the MVP. Revisit after the pilot (P18).
- **Date:** 29 November 2026
- **Labels:** each decision carries its evidence label: **[Confirmed]**, **[PROXY]**, **[Assumption]** or **[NOT YET KNOWN]**.

## 1. Core platform

**Decision:** a custom Django 5.2 (LTS) application on PostgreSQL 16, with server-rendered HTML, HTMX for partial
updates and a PWA service worker for offline lessons. Redis and a Celery worker handle background jobs: channel
sends, scheduled calls, retention tasks. Nginx sits in front. Everything runs under Docker Compose.
**[Assumption]**

**Alternatives reviewed:**

| Option | Strengths | Why not chosen for the MVP |
|---|---|---|
| Moodle | Mature, strong accessibility documentation, offline mobile app | No SMS/USSD/IVR lesson delivery; its messaging model doesn't match the safeguarding rules (no private contact, every mentor message logged) |
| Kolibri | Offline-first, built for low-connectivity settings | Same gap: no SMS/USSD/IVR channels, no mentor-safeguarding model |

Reaching learners on basic phones is the core of the product, and so is the safeguarding model. Building on either
platform would mean writing both of those anyway, plus integrating with an architecture we don't control. A small
Django codebase keeps one content model ("one lesson, many channels", P3) as the single source for every channel.

**Revisit:** after the pilot (P18), check whether the web/PWA side should move to Moodle or Kolibri, with the
phone channels kept as a separate service.

**Why server-rendered HTML rather than a JavaScript single-page app:** first-load weight is limited to 300 KB per
lesson page (`page_weight_budget_kb`, **[Assumption]**, since data costs about US$0.40–0.96/GB). Server-rendered
pages work with screen readers by default and degrade well on low-end Android phones.

## 2. MVP channels

**Decision:** Web/PWA (works offline), SMS, USSD and voice/IVR. WhatsApp is phase 2, behind a feature flag (P8),
because of template approval and per-conversation cost. **[Assumption]**

**Rationale [Confirmed]:** Ghana had 41.8M mobile connections at the end of 2025, but 26.3M internet users
(DataReportal, *Digital 2026: Ghana*). Many people can be reached by phone but not online. The 2021 census puts
female literacy at 65.4% nationally and 32.8% in the Savannah Region (Ghana Statistical Service), so voice and
keypad paths are core, not optional.

**Channel limits:** USSD screens are limited to 160 characters (`ussd_max_chars`). 182 is the technical maximum;
160 is the safe cross-operator limit **[Confirmed]**. Sessions time out after a 60-second idle period
(`ussd_idle_timeout_seconds`, **[Assumption]**, to verify with the aggregator for each network), and every session
can be resumed.

## 3. Capacity and roadmap

One part-time founder, building with Claude Code during a 12-month master's programme. **[Assumption]**

| Weeks | Prompts |
|---|---|
| 1–12 | MVP: P0–P11 |
| 13–20 | P12–P16 |
| After P17 | Pilot ("Pilot Cohort 1"), then P18 |

Run order: P0 → P1 → P2 → P3 → P4 → P5 → P6 → P7 → P9 → P10 → P11 → P13 → P12 → P15 → P16 → P8 (flag) →
P14 (flag only) → P17 → pilot → P18. P13 runs before P12 so that encryption and retention exist before any export.

## 4. Configuration of assumptions

Every ASSUMPTION or PROXY value lives in `config/assumptions.yaml`, with a comment naming its source or
"assumption". It is loaded once at startup into `settings.ASSUMPTIONS`. Startup fails if the file or a required
key is missing, so a view can never silently fall back to a hidden default. When the pilot or primary research
measures a value, update it there and record the source and date.

## 5. Consequences

- We own accessibility, offline sync and channel adapters ourselves, so test coverage (pytest, Playwright, axe-core
  in CI) is part of the definition of done for every prompt.
- Python and the container images are pinned exactly (`requirements.txt`, `requirements-lock.txt`, image tags in
  `docker-compose.yml`), so builds are reproducible.
- `pilot_mode` stays `true` until a Data Protection Commission registration reference is recorded
  **[NOT YET KNOWN]**.
