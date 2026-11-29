import pytest

from core.tasks import ping

pytestmark = pytest.mark.django_db


def test_home_is_semantic_html(client):
    response = client.get("/")
    assert response.status_code == 200
    html = response.content.decode()
    assert '<html lang="en">' in html
    assert '<main id="main"' in html
    assert html.count("<h1") == 1
    assert 'href="#main"' in html  # skip link
    assert "<header" in html and "<footer" in html


def test_healthz_checks_database(client):
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_celery_ping_task():
    assert ping.delay().get(timeout=5) == "pong"
