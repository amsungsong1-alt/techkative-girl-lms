"""Talk UI template tags: the reusable, accessible component library.

Load with ``{% load talk_ui %}``. Every component is listed in talk_ui/components.py, shown on /ui/gallery and
has a manual screen-reader test row in docs/a11y-checklist.md.
"""

import itertools

from django import forms, template
from django.utils.safestring import mark_safe

from talk_ui.icons import svg

register = template.Library()
_uid = itertools.count(1)


@register.simple_tag
def tk_icon(name):
    """Decorative icon. Always place it next to visible text."""
    return mark_safe(svg(name))


@register.inclusion_tag("talk_ui/components/button.html")
def tk_button(label, variant="primary", type="button", icon=None, href=None, name=None, value=None, attrs=""):
    """A button (or a link styled as one when ``href`` is given). ``label`` is the visible text and accessible name.

    variant: "primary" (44x44 px minimum) or "secondary" (44 px tall). ``attrs`` passes extra data-* attributes.
    """
    if not label:
        raise template.TemplateSyntaxError("tk_button needs a visible label.")
    if variant not in {"primary", "secondary"}:
        raise template.TemplateSyntaxError(f"Unknown tk_button variant {variant!r}.")
    return {
        "label": label, "variant": variant, "type": type, "icon": icon, "href": href,
        "name": name, "value": value, "attrs": attrs,
    }


@register.inclusion_tag("talk_ui/components/menu_item.html")
def tk_menu_item(href, label, icon, hint="", current=False):
    """Icon + text menu entry, full-width, 44 px tall. ``hint`` is an optional second line of visible text."""
    if not label:
        raise template.TemplateSyntaxError("tk_menu_item needs a visible label.")
    return {"href": href, "label": label, "icon": icon, "hint": hint, "current": current}


@register.inclusion_tag("talk_ui/components/field.html")
def tk_field(field):
    """Render a bound Django form field with a visible label, linked help text and linked error text."""
    widget = field.field.widget
    auto_id = field.auto_id or f"tk-field-{next(_uid)}"
    help_id = f"{auto_id}-help" if field.help_text else ""
    error_id = f"{auto_id}-error" if field.errors else ""
    describedby = " ".join(x for x in (help_id, error_id) if x)

    if isinstance(widget, (forms.RadioSelect, forms.CheckboxSelectMultiple)):
        kind = "group"
        widget_html = field.as_widget()
    else:
        kind = "checkbox" if isinstance(widget, forms.CheckboxInput) else "input"
        attrs = {}
        if describedby:
            attrs["aria-describedby"] = describedby
        if field.errors:
            attrs["aria-invalid"] = "true"
        if field.field.required and kind == "input":
            attrs["aria-required"] = "true"
        widget_html = field.as_widget(attrs=attrs)

    return {
        "field": field, "kind": kind, "widget_html": widget_html, "auto_id": auto_id,
        "help_id": help_id, "error_id": error_id, "describedby": describedby,
        "required": field.field.required,
    }


@register.inclusion_tag("talk_ui/components/audio_player.html")
def tk_audio(label, transcript, src_opus="", src_mp3="", lang="", preload="none"):
    """Audio player: play/pause, replay 10 s, speed 0.75x/1x/1.25x, and a transcript toggle.

    A transcript is required (rule 2: every audio has a text alternative). Without JavaScript the browser's
    native controls are shown instead of the custom ones.
    """
    if not transcript:
        raise template.TemplateSyntaxError("tk_audio requires a transcript.")
    if not (src_opus or src_mp3):
        raise template.TemplateSyntaxError("tk_audio needs at least one audio source.")
    return {
        "uid": f"tk-audio-{next(_uid)}", "label": label, "transcript": transcript,
        "src_opus": src_opus, "src_mp3": src_mp3, "lang": lang, "preload": preload,
        "speeds": [("0.75", "0.75x"), ("1", "1x"), ("1.25", "1.25x")],
    }


@register.inclusion_tag("talk_ui/components/display_prefs.html", takes_context=True)
def tk_display_prefs(context, next_url=""):
    """The large-text / high-contrast settings form. Works without JavaScript."""
    request = context["request"]
    return {
        "prefs": context.get("tk_display_prefs", {}),
        "next_url": next_url or request.get_full_path(),
        "csrf_token": context.get("csrf_token"),
    }
