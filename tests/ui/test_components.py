import re

import pytest
from django.template import Context, Template, TemplateSyntaxError

from talk_ui.forms import SampleForm
from talk_ui.icons import ICONS, svg


def render(src, **ctx):
    return Template("{% load talk_ui %}" + src).render(Context(ctx))


def test_every_icon_is_decorative():
    for name in ICONS:
        html = svg(name)
        assert 'aria-hidden="true"' in html and 'focusable="false"' in html


def test_unknown_icon_raises():
    with pytest.raises(ValueError):
        svg("nope")


def test_button_text_is_accessible_name_and_icon_hidden():
    html = render('{% tk_button "Start lesson" icon="play" %}')
    assert '<button class="tk-btn tk-btn--primary" type="button"' in html
    assert "<span>Start lesson</span>" in html
    assert 'aria-hidden="true"' in html


def test_link_button_stays_a_link():
    html = render('{% tk_button "Go" href="/x" variant="secondary" %}')
    assert html.startswith('<a class="tk-btn tk-btn--secondary" href="/x"')


def test_button_needs_label():
    with pytest.raises(TemplateSyntaxError):
        render('{% tk_button "" %}')


def test_field_label_help_and_error_are_linked():
    form = SampleForm(data={}, auto_id="f-%s")
    html = render("{% tk_field form.first_name %}", form=form)
    assert '<label class="tk-label" for="f-first_name">First name <span class="tk-required">(required)</span></label>' in html
    assert 'id="f-first_name-help"' in html
    assert 'id="f-first_name-error"' in html
    assert re.search(r'<input[^>]*aria-describedby="f-first_name-help f-first_name-error"', html)
    assert re.search(r'<input[^>]*aria-invalid="true"', html)
    assert "Error: This field is required." in html


def test_valid_field_has_no_invalid_flag():
    form = SampleForm(auto_id="f-%s")
    html = render("{% tk_field form.first_name %}", form=form)
    assert "aria-invalid" not in html
    assert 'aria-describedby="f-first_name-help"' in html


def test_radio_group_uses_fieldset_and_legend():
    form = SampleForm(data={}, auto_id="f-%s")
    html = render("{% tk_field form.language %}", form=form)
    assert html.startswith("<fieldset")
    assert 'aria-describedby="f-language-help f-language-error"' in html
    assert '<legend class="tk-label">Language for lessons' in html


def test_checkbox_label_follows_input():
    form = SampleForm(auto_id="f-%s")
    html = render("{% tk_field form.sms_reminders %}", form=form)
    assert re.search(r'<input type="checkbox"[^>]*id="f-sms_reminders"[^>]*><label for="f-sms_reminders">', html)


def test_menu_item_has_visible_text_and_current_page():
    html = render('{% tk_menu_item "/l" "Lesson" "lesson" hint="Continue" current=True %}')
    assert 'aria-current="page"' in html
    assert '<span class="tk-menu-item__label">Lesson</span>' in html
    assert html.count('aria-hidden="true"') == 2  # leading icon + chevron


def test_audio_requires_transcript():
    with pytest.raises(TemplateSyntaxError, match="transcript"):
        render('{% tk_audio "Label" "" src_mp3="/a.mp3" %}')


def test_audio_player_markup():
    html = render('{% tk_audio "Lesson 1" "Hello" src_opus="/a.opus" src_mp3="/a.mp3" lang="tw" %}')
    assert '<audio id="tk-audio-' in html and " controls " in html  # native fallback before JS
    assert 'type="audio/ogg; codecs=opus"' in html and 'type="audio/mpeg"' in html
    assert html.index("audio/ogg") < html.index("audio/mpeg")  # Opus first
    assert "Back 10 seconds" in html
    for speed in ("0.75", "1", "1.25"):
        assert f'data-speed="{speed}"' in html
    assert 'data-speed="1" aria-pressed="true"' in html
    assert "<details" in html and "Show transcript" in html
    assert 'lang="tw"' in html
