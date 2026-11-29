"""Browser fixtures for Playwright + axe-core tests.

By default tests run against pytest-django's live_server. Set E2E_BASE_URL (e.g. http://localhost:8080) to
test the real Docker Compose stack through Nginx instead, as CI does.
Set PLAYWRIGHT_CHROMIUM_EXECUTABLE to use a pre-installed Chromium.
"""

import os

import pytest
from playwright.sync_api import sync_playwright

# Playwright's sync API runs an event loop; Django's DB guard needs this to allow live_server tests.
os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "true")


@pytest.fixture(scope="session")
def browser():
    launch_args = {}
    executable = os.environ.get("PLAYWRIGHT_CHROMIUM_EXECUTABLE")
    if executable:
        launch_args["executable_path"] = executable
    with sync_playwright() as pw:
        browser = pw.chromium.launch(**launch_args)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture
def base_url(request):
    external = os.environ.get("E2E_BASE_URL")
    if external:
        return external.rstrip("/")
    return request.getfixturevalue("live_server").url
