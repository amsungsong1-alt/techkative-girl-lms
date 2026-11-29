import pytest
from playwright.sync_api import expect
from axe_playwright_python.sync_playwright import Axe

pytestmark = [pytest.mark.e2e, pytest.mark.django_db(transaction=True)]

AXE_OPTIONS = {
    "runOnly": {
        "type": "tag",
        "values": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"],
    }
}


def axe_violations(page):
    violations = Axe().run(page, options=AXE_OPTIONS).response["violations"]
    return [f"{v['id']}: {v['help']} -> {[n['target'] for n in v['nodes']][:3]}" for v in violations]


def set_modes(page, base_url, large_text=False, high_contrast=False):
    page.goto(base_url + "/ui/display")
    page.get_by_label("Large text").set_checked(large_text)
    page.get_by_label("High contrast").set_checked(high_contrast)
    page.get_by_role("button", name="Save display settings").click()
    page.wait_for_load_state()


@pytest.mark.parametrize(
    "large_text,high_contrast",
    [(False, False), (True, False), (False, True), (True, True)],
    ids=["default", "large-text", "high-contrast", "both"],
)
def test_gallery_has_zero_axe_violations_in_every_mode(page, base_url, large_text, high_contrast):
    set_modes(page, base_url, large_text, high_contrast)
    page.goto(base_url + "/ui/gallery")
    classes = page.evaluate("document.documentElement.className")
    assert ("tk-large-text" in classes) == large_text
    assert ("tk-high-contrast" in classes) == high_contrast
    assert axe_violations(page) == []


def test_display_settings_page_has_zero_axe_violations(page, base_url):
    set_modes(page, base_url, large_text=True)
    assert page.get_by_role("status").inner_text() == "Display settings saved."
    assert axe_violations(page) == []


def test_gallery_reflows_at_200_percent_zoom(browser, base_url):
    context = browser.new_context(viewport={"width": 320, "height": 640}, device_scale_factor=2)
    page = context.new_page()
    try:
        page.goto(base_url + "/ui/gallery")
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        assert axe_violations(page) == []
    finally:
        context.close()


def test_touch_targets(page, base_url):
    page.goto(base_url + "/ui/gallery")
    sizes = page.evaluate(
        """() => {
        const visible = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
        const box = el => { const r = el.getBoundingClientRect(); return {w: r.width, h: r.height, html: el.outerHTML.slice(0, 80)}; };
        return {
          primary: [...document.querySelectorAll('main .tk-btn, main .tk-menu-item, main .tk-chip, main summary')].filter(visible).map(box),
          controls: [...document.querySelectorAll('main input[type=checkbox], main input[type=radio]')].filter(visible).map(box),
        };
      }"""
    )
    assert sizes["primary"], "no targets found"
    for t in sizes["primary"]:
        assert t["h"] >= 44 and t["w"] >= 44, t
    for t in sizes["controls"]:
        assert t["h"] >= 24 and t["w"] >= 24, t


def test_icons_are_hidden_and_paired_with_text(page, base_url):
    page.goto(base_url + "/ui/gallery")
    problems = page.evaluate(
        """() => [...document.querySelectorAll('svg.tk-icon')].filter(svg =>
             svg.getAttribute('aria-hidden') !== 'true' || !svg.parentElement.textContent.trim()
           ).map(svg => svg.parentElement.outerHTML.slice(0, 80))"""
    )
    assert problems == []


def test_audio_player_controls(page, base_url):
    page.goto(base_url + "/ui/gallery")
    player = page.locator("[data-tk-audio]")
    audio = player.locator("audio")
    # JavaScript swapped the native controls for the custom ones.
    assert audio.get_attribute("controls") is None
    assert player.locator(".tk-audio__controls").is_visible()
    page.wait_for_function("document.querySelector('[data-tk-audio] audio').readyState >= 1")

    speed = player.get_by_role("button", name="1.25x")
    speed.click()
    assert speed.get_attribute("aria-pressed") == "true"
    assert player.get_by_role("button", name="1x", exact=True).get_attribute("aria-pressed") == "false"
    assert audio.evaluate("a => a.playbackRate") == 1.25

    audio.evaluate("a => { a.currentTime = 2.5; }")
    player.get_by_role("button", name="Back 10 seconds").click()
    assert audio.evaluate("a => a.currentTime") == 0

    player.get_by_role("button", name="Play").click()
    expect(player.get_by_role("button", name="Pause")).to_be_visible()
    assert audio.evaluate("a => !a.paused")
    player.get_by_role("button", name="Pause").click()
    expect(player.get_by_role("button", name="Play")).to_be_visible()
    assert audio.evaluate("a => a.paused")


def test_audio_falls_back_to_native_controls_without_javascript(browser, base_url):
    context = browser.new_context(java_script_enabled=False)
    page = context.new_page()
    try:
        page.goto(base_url + "/ui/gallery")
        assert page.locator("[data-tk-audio] audio").get_attribute("controls") is not None
        assert not page.locator(".tk-audio__controls").is_visible()
    finally:
        context.close()


def test_transcript_toggle(page, base_url):
    page.goto(base_url + "/ui/gallery")
    body = page.locator(".tk-transcript__body")
    assert not body.is_visible()
    page.locator(".tk-transcript summary").click()
    assert body.is_visible() and "test tone" in body.inner_text()


def test_focus_is_visible_on_keyboard_focus(page, base_url):
    page.goto(base_url + "/ui/gallery")
    page.keyboard.press("Tab")  # skip link
    for _ in range(25):
        page.keyboard.press("Tab")
        style = page.evaluate(
            """() => { const s = getComputedStyle(document.activeElement);
                       return {tag: document.activeElement.tagName, outline: s.outlineStyle, width: s.outlineWidth}; }"""
        )
        if style["tag"] == "BODY":
            continue
        assert style["outline"] != "none" and style["width"] != "0px", style
