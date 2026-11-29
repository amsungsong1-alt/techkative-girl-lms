from .preferences import get_preferences, html_classes


def display_preferences(request):
    prefs = get_preferences(request)
    return {"tk_display_prefs": prefs, "tk_html_classes": html_classes(prefs)}
