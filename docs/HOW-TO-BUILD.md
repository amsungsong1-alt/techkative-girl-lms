# How to build the next prompt with Claude Code

Each prompt in [`build-prompts.md`](build-prompts.md) gets its own branch and pull request. Claude Code reads
`CLAUDE.md` automatically, so you don't need to paste the global rules.

## One-time setup (your computer)

1. Install Docker Desktop and start it. Install Git and Python 3.12. On Windows, run Claude Code from Git Bash or WSL.
2. Clone the repo and open the folder in VS Code.
3. Run `cp .env.example .env`, then set `DJANGO_SECRET_KEY` and `POSTGRES_PASSWORD` in `.env`.
4. If you ran the stack under P0, run `docker compose down -v` once (P1 added a custom user model).

## The prompt to paste (change `P2` to the next prompt)

```text
Build prompt P2 from docs/build-prompts.md (section 3) in this repository.

1. Read CLAUDE.md, the P2 prompt and its Acceptance list in docs/build-prompts.md, and CHANGELOG.md to see
   what earlier prompts already built.
2. Run git fetch. Create a branch named p2-<short-name> from the branch of the previous prompt (or from main if
   it is merged).
3. Implement P2 as written, following all 8 global rules in CLAUDE.md. Build learner-facing UI from Talk UI tags;
   any new component goes into talk_ui/components.py, the gallery and docs/a11y-checklist.md. Any new ASSUMPTION
   value goes into config/assumptions.yaml and REQUIRED_KEYS.
4. Write tests that prove each acceptance criterion: pytest for logic, and Playwright + axe for pages.
5. Start the stack with docker compose up -d --build, then run the test commands in README.md, including the
   E2E_BASE_URL=http://localhost:8080 run. Fix failures until everything passes.
6. Update CHANGELOG.md, docs/ and the status line in README.md.
7. Commit, push, and open a pull request against the previous prompt's branch (or main). Report which acceptance
   criteria pass, what is left as a visible gap, and anything that needs my decision.

Never invent data, numbers, quotes or test results. If the prompt is ambiguous or needs a value only I can
supply, stop and ask me.
```

## Order

P0 → P1 → P2 → P3 → P4 → P5 → P6 → P7 → P9 → P10 → P11 → P13 → P12 → P15 → P16 → P8 (flag) → P14 (flag only)
→ P17 → pilot → P18. P8 and P14 are out of numeric order on purpose (see `build-prompts.md`, section 5).

## Before merging each pull request

- CI is green on GitHub.
- Read the "acceptance" checklist in the PR description.
- For anything that says "a tester completes..." (P2, P4, P5), a person still has to do it. Automated tests
  don't replace screen-reader users or semi-literate testers. Record their results in `docs/`.
