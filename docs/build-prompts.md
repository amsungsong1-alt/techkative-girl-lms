# Tech-Kative Girl LMS: Claude Code build prompts (filled and runnable)

**Prepared:** 29 November 2026 · **Replaces the placeholders in** `TechKative_Girl_LMS_Claude_Code_Prompts.md`

**Companion:** `TechKative_MMIE_Assignment_Answers.docx`. It holds the research behind every value used here.

**Build target:** a new repository, e.g. `techkative-girl-lms`, not the ImpactProof repo.

## 0. Read first

Every `{{placeholder}}` from the original file is now filled with one of four kinds of value. Each carries a label:

| Label | Meaning |
|---|---|
| **[Confirmed]** | Taken from a named public source (listed in section 6) |
| **[PROXY]** | Desk research standing in for your own interviews, survey or pilot. It is never presented as your finding. |
| **[Assumption]** | A safe default chosen so the prompt can run. Change it once you have evidence. |
| **[NOT YET KNOWN]** | Only you can supply it. The prompt still runs: it builds the safe default and shows a visible gap. |

How to run the prompts:
- Run them in order, P0 to P18, one per session or branch.
- Paste the **global rules (section 2)** at the top of every session.
- Commit only when a prompt's acceptance criteria pass.

SAWA, CEL and any client data are excluded. Nothing here claims a partnership with ALX, MEST, GhanaNLP, Africa's Talking, any telco or any funder.

---

## 1. Filled values at a glance

| Placeholder | Filled value | Label |
|---|---|---|
| `CORE_PLATFORM_DECISION` | Custom Django 5.x + PostgreSQL + HTMX/PWA. Kolibri and Moodle reviewed and not chosen for the MVP, because neither ships SMS/USSD/IVR channels or the safeguarding model. Revisit at P18. | Assumption |
| `CHANNELS` (MVP) | Web/PWA (offline), SMS, USSD, Voice/IVR. WhatsApp is phase 2 (template approval and per-conversation cost). | Assumption, backed by Confirmed data: 41.8M mobile connections vs 26.3M internet users in Ghana |
| `USSD_MAX_CHARS` | **160** per screen. 182 is the technical maximum; 160 is the safe cross-operator limit. Design for a **60-second** idle timeout, with resumable sessions. | Confirmed (limit); Assumption (timeout, to verify with the aggregator) |
| `PERSONAS` | Five personas (P1 below) | PROXY |
| `LANGUAGES` | MVP: **English, Asante Twi, Dagbani**. Phase 2: Ewe, Ga, Dagaare. | Assumption (northern-Ghana focus) |
| `TTS_APPROVED_LANGUAGES` | **None.** Human-recorded audio only until native-speaker testing passes. Candidates to test: Twi (Khaya TTS is listed); Dagbani TTS is not confirmed in any source. | Confirmed (source disagreement) + Assumption |
| `PAGE_WEIGHT_BUDGET_KB` | **300 KB** first load per lesson page, excluding downloaded audio. Audio as mono Opus at 24 kbps. | Assumption. Data costs about US$0.40–0.96/GB (Cable.co.uk vs NCA). |
| `SAFEGUARDING_AGE_RULES` | Pilot enrols **18–35 only**. Under 18 is a child under the Children's Act 1998 (Act 560). If minors are ever enrolled: guardian consent, no 1:1 adult messaging, group mentoring only. | Confirmed (Act 560) + Assumption |
| `SAFEGUARDING_RESPONSE_TIMES` | Immediate danger: show the emergency route at once and alert the lead. Other reports: acknowledge in 24h, action in 72h. | Assumption (no published standard found) |
| `REPORT_KEYWORD` | SMS keyword **SAFE**; USSD option **4**; IVR key **9**; web button "Report". | Assumption |
| `HARM_CONTROLS` | Six controls (P9 below) | Assumption, from the harm map |
| `RETENTION_RULES` | Learning records: anonymise 24 months after last activity. Consent records: life of account + 24 months. Safeguarding records: never auto-deleted; flagged for legal review at 24 months. | Assumption, pending legal advice |
| `CHANNEL_COST_CAP` | **GHS 10 per learner per month**, all phone channels combined | PROXY. Third-party rates: SMS ≈ GHS 0.035, USSD session ≈ GHS 0.03, voice ≈ GHS 0.20/min. |
| `ROADMAP_AND_CAPACITY` | Founder part-time during the MMIE year + Claude Code. 12-week MVP (P0–P11). P12–P16 in weeks 13–20. Pilot after P17. | Assumption |
| `LOGFRAME` | See P11 | Baseline Confirmed (founder-supplied); targets NOT YET KNOWN |
| `IP_TABLE` | Tech-Kative owns talk-ui / talk-channels / talk-consent. Impact-Receipts owns ImpactProof. The LMS is a Tech-Kative product. | Assumption, pending a signed agreement |
| `AI_POLICY_APPROVED` / `AI_COST_CAP` | **No** for the MVP. If approved later: GHS 2 per learner per month. | Assumption |
| `AARRR_E_SPEC`, `INACTIVITY_DAYS` | See P11; inactivity = **7 days** | Assumption |
| `VERIFIED_PARTNERS` | **None yet.** The board launches empty and only staff-verified listings appear. | NOT YET KNOWN |
| `A11Y_ISSUE_LOG` | No audit yet. The statement says "audit pending" with a date. | NOT YET KNOWN |
| `ETHICS_CHARTER` | Seven red lines (P16 below) | Assumption |
| `DPC_REGISTRATION_REF` | NOT YET KNOWN, so the app runs in pilot mode with a banner | NOT YET KNOWN |
| `PILOT_COHORT_NAME` / `PILOT_THRESHOLDS` | "Pilot Cohort 1"; thresholds in P17 | Assumption |
| `PILOT_RESULTS` | NOT YET KNOWN. P18 runs only after the pilot. | NOT YET KNOWN |

---

## 2. Global rules (paste at the top of every session)

```text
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
```

---

## 3. Build prompts

### P0 · Project setup and architecture record

```text
Create a new Django 5.x project "techkative_lms" (Python 3.12) with PostgreSQL 16, Redis, a Celery worker,
Nginx and Docker Compose (services: web, db, redis, worker, nginx). Add pytest + pytest-django, Playwright for
Python, and axe-core (via axe-playwright-python or by injecting axe.min.js from a pinned npm package). Pin every
dependency exactly in requirements.txt and generate requirements-lock.txt from the built container.

Write docs/ADR-001-architecture.md recording:
- Core platform decision: custom Django + PostgreSQL + server-rendered HTML with HTMX + a PWA service worker.
  Alternatives reviewed: Moodle (strong accessibility docs, offline app) and Kolibri (offline-first). Not chosen for
  the MVP because neither provides SMS/USSD/IVR delivery or the safeguarding/messaging model we need; revisit
  after the pilot. Label: ASSUMPTION.
- MVP channels: web/PWA (offline), SMS, USSD, voice/IVR. WhatsApp is phase 2. Rationale: Ghana had 41.8M mobile
  connections but 26.3M internet users (DataReportal, Digital 2026), so many people are reachable by phone but not
  online.
- Capacity: one part-time founder using Claude Code during a 12-month master's programme; 12-week MVP (P0-P11),
  weeks 13-20 for P12-P16, pilot after P17. Label: ASSUMPTION.

Create config/assumptions.yaml (loaded once at startup into django.conf.settings.ASSUMPTIONS) containing every
value marked ASSUMPTION in later prompts, each with a "source" or "assumption" comment. Start with:
  languages_mvp: [en, tw, dag]   # assumption: English, Asante Twi, Dagbani
  languages_phase2: [ee, gaa, dga]
  ussd_max_chars: 160            # 182 is the max; 160 is the safe cross-operator limit (Clickatell guidance)
  ussd_idle_timeout_seconds: 60  # assumption — verify with aggregator for MTN/Telecel/AT Ghana
  page_weight_budget_kb: 300     # assumption — data cost ~US$0.40-0.96/GB (Cable.co.uk 2025 vs NCA)
  channel_cost_cap_ghs_per_learner_month: 10   # proxy from third-party rate cards — verify
  inactivity_days: 7
  min_subgroup_n: 10
  pilot_mode: true               # true until a DPC registration reference is recorded
Add a GitHub Actions CI workflow that builds the containers, runs pytest, Playwright and axe on every push.
Create CLAUDE.md in the repo containing the global rules above and a short file map.
```

**Acceptance:**
- `docker compose up` serves a semantic HTML home page with zero axe violations.
- CI is green.
- `settings.ASSUMPTIONS` loads, and a test asserts every key exists.

### P1 · Accessible design system ("Talk UI")

```text
Build a reusable Django template component library in an app "talk_ui": buttons, form fields with visible labels
and error text linked by aria-describedby, icon + text menu items, an audio player (play/pause, 0.75x/1x/1.25x
speed, replay 10s) with a transcript toggle, large-text and high-contrast modes stored on the user profile,
skip links, always-visible focus styles, touch targets at least 24x24 CSS px (prefer 44x44 for primary actions).
Icons always carry text labels for screen readers.

Honour these personas (label: PROXY — built from desk research, replace with co-design findings):
1. Rural learner, semi-literate, shared basic (non-smartphone) phone, speaks Dagbani; reaches the LMS by USSD/IVR.
2. Partially sighted learner, own low-end Android with TalkBack, prefers large text and audio.
3. Young mother studying late at night on a shared smartphone with limited data; needs offline lessons, quick
   lock, and discreet notifications.
4. Programme officer: tracks cohort progress and safeguarding queue on a laptop.
5. Volunteer mentor: vetted, uses web or WhatsApp later; never sees learner contact details.
Create /ui/gallery listing every component with accessibility notes. Write docs/a11y-checklist.md with a manual
TalkBack + NVDA test row per component (results left blank — to be filled by a human tester).
```

**Acceptance:**
- axe passes on `/ui/gallery`.
- The checklist exists with one row per component.

### P2 · Accounts, accessible login and consent

```text
Implement roles: learner, mentor, programme_officer, safeguarding_lead, admin. Login: phone number + one-time
SMS code, or a 4-6 digit PIN the learner chooses. No passwords, no CAPTCHAs. Shared-phone support: a visible
"Lock" button, auto-logout after 10 minutes idle (configurable), discreet notification text with no course or
personal details.

Consent flow available as text AND human-recorded audio in the MVP languages (en, tw, dag), recording consent
version, language, channel and timestamp. Audio files may be missing at first: show "Audio coming soon" and log a
content gap — never synthesise speech here.

Age rule: the pilot enrols ages 18-35 only. Collect year of birth; if under 18, do not create a learner account —
show a message explaining the pilot is for adults and offer to notify a guardian-approved programme later. Put a
code comment citing the Children's Act 1998 (Act 560) definition of a child as under 18, and a TODO to confirm
Act 843's rules on children's data with the Data Protection Commission before any under-18 enrolment.
Store accommodation preferences (audio-first, large text, screen reader, SMS-only, USSD-only), never diagnoses
or disability types.
```

**Acceptance:**
- A tester completes sign-up with audio guidance (or the "audio coming soon" path recorded as a gap).
- Screen-reader sign-up works.
- Under-18 sign-up is refused.
- Consent records are queryable by version.

### P3 · Content model: one lesson, many channels

```text
Create Lesson -> ordered Units. Unit types: text (plain language, max 400 chars per unit), audio (one file per
language, transcript required), image (alt text required unless flagged decorative), quiz item (question + 2-4
options; each option has an audio file per language and a keypad digit). Each unit stores channel renderings:
web, SMS (<=160 chars per part, max 3 parts), USSD (menu text <= settings.ASSUMPTIONS["ussd_max_chars"]),
IVR (audio prompt + keypad map). The authoring admin must refuse to publish a unit missing alt text, transcript,
or any MVP channel rendering (web, SMS, USSD, IVR). Show a content-gap report per language.
Seed one lesson "What is Git?" marked SAMPLE, using only standard Git definitions; leave Twi/Dagbani text and audio
empty (gaps), never machine-translated.
```

**Acceptance:**
- Publishing is blocked when the accessibility fields are missing.
- The sample lesson renders in all four MVP channels in English.
- The gap report lists missing Twi/Dagbani assets.

### P4 · Web/PWA learning experience with offline lessons

```text
Build learner pages: My Path, Lesson player (text + audio + images), Quiz, Progress. A service worker caches
downloaded lessons and audio for offline use; quiz answers queue offline and sync later with client timestamps
and server-side idempotency keys. Show storage used per lesson and let learners delete downloads.
Page weight budget: settings.ASSUMPTIONS["page_weight_budget_kb"] (300 KB) per lesson page on first load,
excluding downloaded audio; encode audio as mono Opus 24 kbps with an MP3 fallback. Audio-first mode: auto-play
the unit audio, one large play button, minimal text. Add a Playwright test that throttles to a 3G profile and
fails if first-load transfer exceeds the budget.
```

**Acceptance:**
- A downloaded lesson completes in airplane mode.
- The 3G budget test passes.
- The screen reader announces quiz results and progress.

### P5 · Voice-first mode for semi-literate learners

```text
Add voice-first mode across web and IVR: every screen has an audio prompt explaining the choices; icons are
paired with spoken labels; answers by tapping large icons or pressing keypad digits; navigation never requires
reading. Use human-recorded audio for core prompts in en, tw, dag. Machine TTS: none approved yet
(TTS_APPROVED_LANGUAGES = []). Build a TTSProvider interface with a disabled GhanaNLP Khaya implementation behind
a feature flag per language, enabled only when a native-speaker test record exists in docs/usability/tts/<lang>.md
with a pass decision. Fallback when a prompt is missing: English human audio + a logged content gap.
```

**Acceptance:**
- With TTS disabled, a learner completes the sample lesson and quiz without reading, in English.
- Missing-language gaps are logged.
- A test proves TTS can't be enabled without a test record.

### P6 · SMS and USSD channel adapters

```text
Implement a ChannelAdapter interface with SMSAdapter and USSDAdapter using Africa's Talking's Python SDK
(provider swappable; credentials from environment variables, never committed). USSD menu (<=160 chars per
screen): 1 Lesson / 2 Quiz / 3 Progress / 4 Help & Report. Sessions are resumable: store the last step so a
learner who times out (idle timeout from settings, default 60s) resumes where they stopped on the next dial.
SMS: lesson parts and quiz by reply digits; STOP opts out; SAFE opens a safeguarding report.
Log every message/session with cost. Per-learner monthly cap = settings.ASSUMPTIONS
["channel_cost_cap_ghs_per_learner_month"] (GHS 10, PROXY from third-party rate cards: SMS ~GHS 0.035, USSD
session ~GHS 0.03, voice ~GHS 0.20/min — replace with the real aggregator rate card). When a learner reaches 80%
of the cap, alert the programme officer; at 100%, pause non-essential sends and alert again — never silently drop
the learner, and never block a safeguarding report. No personal data in message bodies.
Write sandbox tests with recorded fake callbacks for every menu path.
```

**Acceptance:**
- A full lesson and quiz work on a USSD/SMS simulator.
- Cost logs exist per learner.
- The cap behaviour is tested, and SAFE always works, including at the cap.

### P7 · Voice (IVR) lessons and quizzes

```text
Add VoiceAdapter: inbound calls and scheduled outbound calls play lesson audio units, collect quiz answers by
keypad, "*" repeats, "9" opens Help & Report. Support "call me back": the learner sends a missed call or USSD
request and the system calls them, so the learner spends no airtime. Language selection at call start (1 English,
2 Twi, 3 Dagbani). Log call duration and cost; report cost per completed lesson by channel.
```

**Acceptance:**
- An audio-only learner can pass the same quiz as a web learner.
- Cost per completed lesson is reported.

### P8 · WhatsApp micro-learning (phase 2, build behind a flag)

```text
Behind feature flag WHATSAPP_ENABLED (default off): deliver lesson units as WhatsApp messages and voice notes via
the WhatsApp Business Cloud API; accept quiz replies as digits; respect opt-in and message-template rules; mirror
progress into the core learner record. Log cost per conversation.
```

**Acceptance:**
- With the flag on, progress matches whichever channel the learner uses.
- With it off, nothing changes.

### P9 · Mentoring with safeguarding built in ("Talk Safe")

```text
Implement mentor-learner matching (programme officer approves each match), in-platform messaging (text + voice
notes) and scheduled check-ins by SMS/voice for offline learners. Mentors require vetting_status = "cleared"
(recorded by the safeguarding lead with date and method) before matching.
Harm controls (from the harm map, label ASSUMPTION):
1. Grooming/exploitation: no contact details exposed; messages logged and reviewable; keyword alerts on requests
   to move off-platform or for money/photos/meetings.
2. Scam opportunities: only staff-verified listings (P10).
3. Shared-phone exposure: lock button, discreet notifications, no content in SMS previews.
4. Disclosure of disability: preferences only, never diagnoses; officers see aggregate accommodation counts only.
5. Cost harm: learners never pay for platform calls/messages (call-me-back, cost cap alerts).
6. Misinformation: AI off in MVP; lesson content reviewed before publish.
Reporting on every channel: USSD option 4, SMS keyword SAFE, IVR key 9, web "Report" button. Response times
(ASSUMPTION — no published standard found; confirm with the safeguarding lead): immediate-danger reports show the
emergency route at once (Ghana Police / Domestic Violence and Victim Support Unit contacts stored in config, to be
verified locally) and alert the safeguarding lead by SMS and email; all other reports acknowledged within 24 hours
and actioned within 72 hours, with an overdue alert. Learners can block a mentor at any time.
```

**Acceptance:**
- A report from each channel reaches the safeguarding queue in a test.
- Mentors can't see contact details.
- Overdue alerts fire in a time-travel test.

### P10 · Portfolio, CV and verified opportunities

```text
Learners build a simple portfolio (projects, optional GitHub link, skills) and export an accessible CV (tagged PDF
+ plain text + an audio summary recorded by the learner, never synthesised). Opportunities board: only listings
verified by staff, with verifier name, date and source URL; unverified listings cannot be published and there is
no auto-import. VERIFIED_PARTNERS is empty at launch: show "No verified opportunities yet" rather than sample jobs.
```

**Acceptance:**
- The CV PDF passes an accessibility check (e.g. veraPDF for PDF/UA, or a tagged-structure test).
- Unverified listings can't be published.

### P11 · Programme dashboard and outcome tracking

```text
Programme officers see cohort progress by channel and subgroup (age band 18-24 / 25-35, accommodation type,
location rural/urban, literacy mode text/audio), dropout-risk alerts (no activity in settings.ASSUMPTIONS
["inactivity_days"] = 7 days), and outcomes: completion, opportunity/job/income at 6 months, each recorded with an
evidence type (self-report / employer confirmation / document seen) and verifier. Withhold any subgroup statistic
with fewer than 10 learners ("too few to report").

Metrics (AARRR + E, label ASSUMPTION):
- Acquisition: learners enrolled (by channel of first contact)
- Activation: first lesson completed within 7 days of enrolment
- Retention: active in week 4
- Referral: enrolments citing a learner referral
- Revenue: sponsored seats paid by partners/funders
- Equity: each metric's gap between the best and worst subgroup, flagged when > 15 percentage points

Logframe (store in docs/logframe.md and as configuration):
- Impact: more young women from underserved communities in paid or self-employed digital work.
- Outcome 1: % of completers in a tech opportunity, job or income-earning activity at 6 months (evidence-typed).
- Output 1: # learners completing the core path, by channel and subgroup.
- Output 2: # mentoring sessions held with no unresolved safeguarding report.
- Baseline (founder-reported, 2023 Girl Empowerment Program): 20 young women onboarded into the ALX Software
  Engineering Programme; of these, one passed the probationary stage and one progressed to a university tech
  programme and now runs a tech business. Record this as baseline text with source "founder records" — do not
  compute rates from it.
- Targets: NOT YET KNOWN — leave target fields empty and show "target not set".
```

**Acceptance:**
- Subgroup suppression is tested.
- No outcome can be recorded without an evidence type.
- Empty targets render as "target not set".

### P12 · Export outcomes to ImpactProof

```text
Export each cohort outcome indicator as an ImpactProof submission CSV matching ImpactProof's portfolio template
columns (result_statement, indicator, baseline, target, achievement, timeframe, target_group, geographic_scope,
disaggregation, evidence_type, evidence_description, verified_by, recency). Unknown fields are left empty, never
guessed. Behind a flag, also call ImpactProof's Scoring API (POST /v1/score) when an API URL and key are
configured; show returned confidence/clarity scores and top fixes on the dashboard. With no API configured, the
CSV path works unchanged.
```

**Acceptance:**
- An exported CSV imports into ImpactProof without manual edits.
- Missing fields show as gaps.

### P13 · Privacy, security and data rights

```text
Field-level encryption (Fernet or django-cryptography) for accommodation preferences, safeguarding reports and
mentor messages; append-only audit log of staff access; data export and deletion on learner request by web,
SMS keyword DATA, or via staff for voice-only learners (logged with the staff member's name).
Retention (ASSUMPTION pending legal advice): learning records anonymised 24 months after last activity; consent
records kept for the life of the account + 24 months; safeguarding records never auto-deleted — flagged for
legal review at 24 months. Implement as a daily Celery task with a dry-run report.
DPC registration reference: NOT YET KNOWN -> settings.ASSUMPTIONS["pilot_mode"] stays true: show a banner to staff
"Pilot mode: Data Protection Commission registration pending" and block enrolment beyond 50 learners until a
reference is entered by an admin.
```

**Acceptance:**
- Deletion removes personal data and keeps anonymised aggregates.
- The access log is append-only, and a test confirms update and delete are refused.
- The 50-learner pilot-mode cap is tested.

### P14 · AI study helper (disabled; build only the switch)

```text
AI_POLICY_APPROVED = no for the MVP. Do not build the helper. Add only: a feature flag AI_HELPER_ENABLED=false, a
docs/ai-policy.md stating the conditions for enabling it (answers strictly from the current lesson via retrieval,
cites the unit, says "I don't know — ask your mentor" otherwise, never grades/certifies/gives job advice, cost cap
GHS 2 per learner per month, red-team tests for out-of-scope, personal-data and fabricated-fact prompts), and a
test asserting the flag is false by default.
```

**Acceptance:**
- The flag defaults to off.
- The policy document exists.

### P15 · Shared "Tech-Kative Talk" packages

```text
Extract reusable packages inside the repo (packages/talk_ui, packages/talk_channels, packages/talk_consent) with
their own tests and README. Ownership (ASSUMPTION until a signed agreement): Tech-Kative owns these packages;
ImpactProof (owned by Impact-Receipts) may use them under licence. Add a LICENSE-NOTE.md saying the licence is
pending. Do not include any client- or partner-specific code.
```

**Acceptance:**
- The LMS consumes the packages with no test regressions.

### P16 · Public accessibility statement and "Tech-Kative Promise"

```text
Add public pages, each available as text and human-recorded audio (audio may be a recorded gap at first):
- Accessibility Statement: target WCAG 2.2 AA; status "independent audit pending — first audit planned before
  pilot launch"; known gaps generated from the content-gap report and an issues list; how to report a barrier by
  any channel (SMS SAFE is for safety; barriers use SMS keyword HELP, USSD option 4, IVR key 9, web form);
  response within 5 working days (ASSUMPTION).
- Tech-Kative Promise (red lines, ASSUMPTION): we never sell learner data; no advertising; we never store
  diagnoses; we never publish unverified opportunities; AI never grades or certifies; learners never pay for
  platform calls or messages; we report outcomes honestly, including what didn't work.
Link both from every page footer and from USSD/IVR help.
```

**Acceptance:**
- The pages are reachable from the footer and the USSD/IVR help paths.

### P17 · Pilot readiness and launch

```text
Create pilot mode for cohort "Pilot Cohort 1" with these thresholds shown on the dashboard (ASSUMPTION — revise
before launch): at least 30 learners enrolled with at least 10 reached through a phone-only channel (SMS/USSD/IVR);
activation >= 60%; week-4 retention >= 50%; no subgroup more than 15 percentage points below the best subgroup on
completion; 100% of safeguarding reports acknowledged within 24h; cost per completed lesson reported per channel.
Build a launch checklist page with items: DPC registration (or pilot cap active), safeguarding lead named and
trained, mentors vetted, consent audio recorded in en/tw/dag (or gaps listed), USSD/SMS/IVR tested on all three
networks, accessibility check done with at least 2 screen-reader users and 3 semi-literate testers, feedback
channel live. Each item is green or blocked with a named reason. Generate a pilot report template that fills only
from recorded data.
```

**Acceptance:**
- The go-live button is disabled until every item is green or blocked with a reason.

### P18 · Post-pilot learning update (run only after the pilot)

```text
PILOT_RESULTS: NOT YET KNOWN. When the pilot ends, run: generate the pilot report from recorded data; update the
ADRs, roadmap, config/assumptions.yaml (replace each ASSUMPTION/PROXY value that the pilot measured, noting the
source and date) and the accessibility statement; open an issue for every subgroup or channel where completion
lagged. Never change a published number — add dated corrections.
```

---

## 4. Non-code checklist (Tech-Kative)

**Legal**
- [ ] Register with the Data Protection Commission before holding learner data. Until then the LMS runs in capped pilot mode.
- [ ] Check the Tech-Kative name in Ghana's business and trademark registries; another business posts under #TechKative.
- [ ] Sign the Tech-Kative ↔ Impact-Receipts development and IP agreement (who owns what, licence terms).
- [ ] Confirm with the DPC how Act 843 handles children's data before any under-18 enrolment.

**Safeguarding**
- [ ] Name and train a safeguarding lead. Keeping Children Safe offers free introductory courses.
- [ ] Write a mentor vetting method, and verify local emergency and DOVVSU contacts for the regions you pilot in.

**Verify before relying on a number**
- [ ] Get the aggregator's real Ghana rate card (SMS, USSD, voice) and replace the GHS 10 cap assumption.
- [ ] Confirm USSD screen length and idle timeout per network (MTN, Telecel, AT).
- [ ] Test Khaya TTS with native speakers for Twi and Dagbani, recording a pass or fail per language.

**Primary evidence (replaces PROXY)**
- [ ] Run co-design sessions with 5+ learners per persona, including semi-literate, partially sighted and phone-only learners.
- [ ] Interview 5 payer prospects (NGOs, CSR teams, government skills programmes) about sponsored seats.
- [ ] Run the pilot (P17) and record outcomes with evidence types.

**Funding**
- [ ] Note that the MEST/Mastercard Foundation EdTech Fellowship (Ghana) requires 3+ years operating and a working product with active users. Tech-Kative isn't eligible yet, so track it for later.

**Brand**
- [ ] Fix the 20 vs 25 count across the website and LinkedIn, and use 20 everywhere.

---

## 5. Run order and dependencies

P0 → P1 → P2 → P3 → P4 → P5 → P6 → P7 → P9 → P10 → P11 → P13 → P12 → P15 → P16 → P8 (flag) → P14 (flag only) → P17 → pilot → P18.

P13 runs before P12 so that encryption and retention exist before any export.

---

## 6. Sources

- DataReportal, *Digital 2026: Ghana* (41.8M mobile connections end-2025; 26.3M internet users Oct 2025): <https://datareportal.com/reports/digital-2026-ghana>
- Ghana Statistical Service, 2021 PHC Vol 3D *Literacy and Education*: literacy 69.8%, female 65.4%, male 74.1%; Savannah 32.8%, Greater Accra 87.9%. <https://census2021.statsghana.gov.gh/gssmain/fileUpload/reportthemesub/2021%20PHC%20General%20Report%20Vol%203D_Literacy%20and%20Education.pdf> · coverage: <https://www.graphic.com.gh/news/general-news/literacy-rate-now-69-8-per-cent.html>
- Ghana Statistical Service, *Disability in Ghana* (2021 PHC): <https://statsghana.gov.gh/gssmain/fileUpload/pressrelease/Disability%20in%20Ghana.pdf>
- GSMA, *Mobile Gender Gap Report*: <https://www.gsma.com/r/gender-gap/>
- GhanaNLP Khaya SDK, language tables: <https://khaya-sdk.readthedocs.io/en/latest/languages/> · Khaya app listing: <https://apps.apple.com/us/app/khaya/id1549294522>
- USSD length: Clickatell <https://www.clickatell.com/faqs/answer/whats-the-maximum-character-length-for-ussd> · Wikipedia <https://en.wikipedia.org/wiki/Unstructured_Supplementary_Service_Data> · Africa's Talking help <https://help.africastalking.com/>
- Third-party Ghana channel rates (PROXY): Arkesel <https://arkesel.com/?p=10> · HelloDuty <https://helloduty.com/country/ghana> · Twilio Ghana SMS <https://www.twilio.com/en-us/sms/pricing/gh>
- Data cost: Citi Newsroom (Cable.co.uk US$0.40 vs NCA US$0.96 per GB) <https://citinewsroom.com/2025/02/data-cost-in-ghana-remains-high-despite-low-cost-ranking/> · NCA <https://www.nca.org.gh/wp-content/uploads/2024/07/The-Cost-of-1GB-of-Data-in-Ghana.pdf>
- Children's Act 1998 (Act 560): <https://www.refworld.org/node/20922> · UNICEF Ghana, *Child Online Safety: Legislation and Policy Gaps*: <https://www.unicef.org/ghana/reports/child-online-safety-legislation-and-policy-gaps>
- Keeping Children Safe, International Child Safeguarding Standards: <https://www.keepingchildrensafe.global/international-child-safeguarding-standards/>
- W3C, WCAG 2.2: <https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/>
- Moodle accessibility: <https://docs.moodle.org/en/Accessibility> · Kolibri: <https://www.learningequality.org/kolibri/>
- MEST/Mastercard Foundation EdTech Fellowship (eligibility, US$60k): <https://meltwater.org/edtech-fellows>
- Soronko Academy / Tech Needs Girls: <https://en.wikipedia.org/wiki/Regina_Honu> · <https://soronkoacademy.com/>
- Ministry of Communication, One Million Coders update (May 2026): <https://moc.gov.gh/2026/05/29/more-than-12000-learners-complete-courses-under-one-million-coders-program/>
- UNESCO, 3-2-1 Service (IVR): <https://unesdoc.unesco.org/ark:/48223/pf0000260595>
