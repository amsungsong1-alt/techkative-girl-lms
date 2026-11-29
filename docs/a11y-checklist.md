# Talk UI manual accessibility checklist

Automated checks (axe-core in CI) catch only part of WCAG 2.2 AA. Each component on `/ui/gallery` also needs a
manual test by a human, with **TalkBack** (Android, Chrome) and **NVDA** (Windows, Firefox or Chrome).

**Results are left blank on purpose.** Fill them in only after a real test. Write *Pass*, *Fail* (link an issue)
or *Not tested*, with the tester's initials and the date. Never fill a result in on someone's behalf (CLAUDE.md
rule 1).

Test setup: a low-end Android phone (TalkBack, at the largest font size); a Windows laptop (NVDA, and at 200%
browser zoom). Test once in the default mode and once with **High contrast** on (`/ui/display`).

| Component | What to check | TalkBack result | NVDA result | Tester | Date | Notes |
|---|---|---|---|---|---|---|
| Skip link | First swipe/Tab lands on "Skip to main content"; activating it moves focus to the main content |  |  |  |  |  |
| Focus indicator | Focus outline is visible on every control in default and high-contrast modes (NVDA/keyboard only; TalkBack shows its own focus box) | n/a |  |  |  |  |
| Buttons | Each button is announced with its visible text and as "button"; link-buttons are announced as "link"; icons are not announced |  |  |  |  |  |
| Form fields | Label, "(required)", help text and error text are all announced when the field gets focus; radio group announces its legend; invalid fields are announced as invalid |  |  |  |  |  |
| Icon and text menu items | Each item is announced as a link with its label and hint; the current item is announced as "current page"; the order matches the USSD menu |  |  |  |  |  |
| Audio player | Play/Pause label changes are announced; "Back 10 seconds" works; the speed buttons announce pressed/not pressed; the transcript toggle announces expanded/collapsed and the transcript can be read |  |  |  |  |  |
| Display settings (large text and high contrast) | Both checkboxes are announced with their state; after saving, the page reloads in the chosen mode and the setting persists on the next visit |  |  |  |  |  |
| Status messages | "Display settings saved." is announced after saving without focus having to move to it |  |  |  |  |  |
