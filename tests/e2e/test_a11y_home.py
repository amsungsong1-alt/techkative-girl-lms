import pytest
from axe_playwright_python.sync_playwright import Axe

pytestmark = [pytest.mark.e2e, pytest.mark.django_db(transaction=True)]

# WCAG 2.0/2.1/2.2 A and AA rules plus axe best practices.
AXE_OPTIONS = {
    "runOnly": {
        "type": "tag",
        "values": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"],
    }
}


def run_axe(page):
    results = Axe().run(page, options=AXE_OPTIONS)
    return results.response["violations"]


def test_home_has_zero_axe_violations(page, base_url):
    page.goto(base_url + "/")
    assert page.locator("h1").inner_text() == "Tech-Kative Girl"
    violations = run_axe(page)
    assert violations == [], "\n".join(f"{v['id']}: {v['help']} ({len(v['nodes'])} nodes)" for v in violations)


def test_home_has_zero_axe_violations_at_200_percent_zoom(browser, base_url):
    # 200% zoom on a 640px-wide window reflows like a 320 CSS px viewport (WCAG 1.4.10).
    context = browser.new_context(viewport={"width": 320, "height": 640}, device_scale_factor=2)
    page = context.new_page()
    try:
        page.goto(base_url + "/")
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        assert run_axe(page) == []
    finally:
        context.close()


def test_skip_link_is_first_focus_and_moves_to_main(page, base_url):
    page.goto(base_url + "/")
    page.keyboard.press("Tab")
    focused = page.evaluate("document.activeElement.getAttribute('href')")
    assert focused == "#main"
    page.keyboard.press("Enter")
    assert page.evaluate("document.activeElement.id") == "main"


def test_axe_detects_a_real_violation(page, base_url):
    """Guard against a silent no-op: axe must flag an image with no alt text."""
    page.goto(base_url + "/")
    page.evaluate("document.querySelector('main').insertAdjacentHTML('beforeend', '<img src=\"x.png\">')")
    assert "image-alt" in {v["id"] for v in run_axe(page)}
