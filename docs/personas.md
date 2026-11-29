# Personas

> **Label: PROXY.** These personas are built from desk research (see `docs/build-prompts.md`, section 6). They
> are not findings from our own interviews. Replace them with co-design findings: 5 or more learners per persona,
> including semi-literate, partially sighted and phone-only learners (non-code checklist, "Primary evidence").

| ID | Persona | Device and channel | Design implications |
|---|---|---|---|
| P1 | Rural learner, semi-literate, speaks Dagbani | Shared basic (non-smartphone) phone; USSD and voice/IVR | Every task can be done by listening and pressing keys. USSD screens of 160 characters or fewer, resumable sessions. Human-recorded audio in Dagbani. |
| P2 | Partially sighted learner | Own low-end Android phone with TalkBack; prefers large text and audio | Screen-reader support everywhere, large-text and high-contrast modes, transcripts for all audio, and nothing that depends on colour alone. |
| P3 | Young mother studying late at night | Shared smartphone with limited data | Offline lessons, a quick Lock button, discreet notifications with no course details, small page weight. |
| P4 | Programme officer | Laptop | Tracks cohort progress and the safeguarding queue. Needs keyboard-friendly dashboards and tables. |
| P5 | Volunteer mentor | Web (WhatsApp in phase 2) | Vetted before matching. Never sees learner contact details; all contact goes through the platform and is logged. |

Where these come from (contextual data, labelled **[Confirmed]** in the build prompts):

- Ghana had 41.8M mobile connections but 26.3M internet users (DataReportal, *Digital 2026: Ghana*).
- Literacy was 69.8% overall and 65.4% for women; 32.8% in the Savannah Region (Ghana Statistical Service, 2021 PHC).

Each Talk UI component lists the personas it serves on `/ui/gallery`.
