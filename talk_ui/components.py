"""Registry of Talk UI components.

Drives /ui/gallery and is checked against docs/a11y-checklist.md by tests: adding a component here without a
checklist row fails the test suite.

Personas (PROXY, see docs/personas.md): P1 rural semi-literate USSD/IVR learner, P2 partially sighted TalkBack
user, P3 young mother on a shared phone, P4 programme officer, P5 volunteer mentor.
"""

COMPONENTS = [
    {
        "slug": "skip-link",
        "name": "Skip link",
        "personas": ["P2", "P4"],
        "notes": [
            "First focusable element on every page; becomes visible on focus.",
            "Moves focus to <main id=\"main\"> so keyboard and screen-reader users skip the header.",
        ],
    },
    {
        "slug": "focus",
        "name": "Focus indicator",
        "personas": ["P2", "P4"],
        "notes": [
            "Every interactive element shows a 3 px outline with a 2 px offset on keyboard focus (:focus-visible).",
            "The outline colour changes in high-contrast mode so it stays visible (WCAG 2.4.7, 2.4.11).",
        ],
    },
    {
        "slug": "button",
        "name": "Buttons",
        "personas": ["P1", "P2", "P3"],
        "notes": [
            "Visible text is the accessible name; icons are decorative (aria-hidden).",
            "Primary buttons are at least 44x44 CSS px; secondary buttons are 44 px tall (WCAG 2.5.8 needs 24).",
            "Links styled as buttons stay links (<a>) so screen readers announce them correctly.",
        ],
    },
    {
        "slug": "form-field",
        "name": "Form fields",
        "personas": ["P1", "P2", "P3"],
        "notes": [
            "Every field has a visible <label>; required fields say \"(required)\" in words, not only an asterisk.",
            "Help and error text are linked with aria-describedby; invalid fields get aria-invalid=\"true\".",
            "Radio and checkbox groups use <fieldset> and <legend>.",
            "Error text starts with \"Error:\" so it does not rely on colour.",
        ],
    },
    {
        "slug": "menu-item",
        "name": "Icon and text menu items",
        "personas": ["P1", "P2", "P3"],
        "notes": [
            "Each item pairs an icon with visible text; the text is the accessible name.",
            "Full-width, at least 44 px tall. The current page is marked with aria-current=\"page\".",
            "Menu order matches the USSD menu (1 Lesson, 2 Quiz, 3 Progress, 4 Help & Report).",
        ],
    },
    {
        "slug": "audio-player",
        "name": "Audio player",
        "personas": ["P1", "P2", "P3"],
        "notes": [
            "Play/pause, replay 10 seconds, and speed 0.75x / 1x / 1.25x (aria-pressed shows the current speed).",
            "The play button's label changes between \"Play\" and \"Pause\".",
            "A transcript is required and opens with a native <details> toggle.",
            "Without JavaScript the browser's own audio controls appear instead.",
            "Opus first (small files), MP3 fallback.",
        ],
    },
    {
        "slug": "display-modes",
        "name": "Display settings (large text and high contrast)",
        "personas": ["P2", "P3"],
        "notes": [
            "Large text sets the base font to 125%; high contrast uses white or yellow on black.",
            "Saved on the learner's profile when signed in, or in the session before sign-up.",
            "A plain form: works without JavaScript.",
            "The browser's \"more contrast\" setting (prefers-contrast: more) turns on high contrast automatically.",
        ],
    },
    {
        "slug": "status-message",
        "name": "Status messages",
        "personas": ["P2"],
        "notes": [
            "Confirmations such as \"Display settings saved\" use role=\"status\" so screen readers announce them "
            "without moving focus (WCAG 4.1.3).",
        ],
    },
]

COMPONENT_NAMES = [c["name"] for c in COMPONENTS]
