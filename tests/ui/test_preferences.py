import pytest
from django.contrib.auth import get_user_model

from talk_ui.models import DisplayPreferences

pytestmark = pytest.mark.django_db


def test_anonymous_preferences_are_kept_in_session(client):
    response = client.post("/ui/preferences", {"large_text": "on", "next": "/ui/gallery"})
    assert response.status_code == 302 and response["Location"] == "/ui/gallery"
    html = client.get("/ui/gallery").content.decode()
    assert '<html lang="en" class="tk-large-text">' in html
    assert "Display settings saved." in html


def test_signed_in_preferences_are_stored_on_profile(client):
    user = get_user_model().objects.create_user(username="sample-learner")
    client.force_login(user)
    client.post("/ui/preferences", {"high_contrast": "on"})
    prefs = DisplayPreferences.objects.get(user=user)
    assert prefs.high_contrast is True and prefs.large_text is False
    # A new session for the same user still gets the mode.
    client.logout()
    client.force_login(user)
    assert 'class="tk-high-contrast"' in client.get("/").content.decode()


def test_unchecking_turns_modes_off(client):
    client.post("/ui/preferences", {"large_text": "on", "high_contrast": "on"})
    client.post("/ui/preferences", {})
    assert "<html lang=\"en\">" in client.get("/").content.decode()


def test_open_redirect_is_refused(client):
    response = client.post("/ui/preferences", {"next": "https://evil.example/"})
    assert response["Location"] == "/ui/display"


def test_preferences_require_post(client):
    assert client.get("/ui/preferences").status_code == 405


def test_display_settings_page_is_linked_from_footer(client):
    html = client.get("/").content.decode()
    assert 'href="/ui/display"' in html
    assert client.get("/ui/display").status_code == 200
