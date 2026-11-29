"""Read and write display preferences.

Signed-in users: stored on their profile (DisplayPreferences). Anonymous visitors: stored in the session, so
the modes work before sign-up too. On a shared phone the session ends when the browser data is cleared or,
after P2, when the learner presses Lock.
"""

from .models import DisplayPreferences

FIELDS = ("large_text", "high_contrast")
SESSION_KEY = "tk_display_prefs"


def get_preferences(request) -> dict:
    user = getattr(request, "user", None)
    if user is not None and user.is_authenticated:
        prefs = DisplayPreferences.objects.filter(user=user).first()
        if prefs is None:
            return {f: False for f in FIELDS}
        return {f: getattr(prefs, f) for f in FIELDS}
    stored = request.session.get(SESSION_KEY, {}) if hasattr(request, "session") else {}
    return {f: bool(stored.get(f, False)) for f in FIELDS}


def save_preferences(request, values: dict) -> None:
    clean = {f: bool(values.get(f, False)) for f in FIELDS}
    if request.user.is_authenticated:
        DisplayPreferences.objects.update_or_create(user=request.user, defaults=clean)
    else:
        request.session[SESSION_KEY] = clean


def html_classes(prefs: dict) -> str:
    classes = []
    if prefs.get("large_text"):
        classes.append("tk-large-text")
    if prefs.get("high_contrast"):
        classes.append("tk-high-contrast")
    return " ".join(classes)
