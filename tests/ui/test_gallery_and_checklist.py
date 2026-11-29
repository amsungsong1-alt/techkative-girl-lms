from pathlib import Path

import pytest
from django.conf import settings

from talk_ui.components import COMPONENTS, COMPONENT_NAMES

CHECKLIST = Path(settings.BASE_DIR) / "docs" / "a11y-checklist.md"


@pytest.mark.django_db
def test_gallery_lists_every_component_with_notes(client):
    html = client.get("/ui/gallery").content.decode()
    for c in COMPONENTS:
        assert f'id="{c["slug"]}"' in html
        assert c["notes"], f"{c['name']} has no accessibility notes"
    assert "SAMPLE" in html


def test_checklist_has_one_row_per_component():
    rows = [line for line in CHECKLIST.read_text(encoding="utf-8").splitlines() if line.startswith("| ")]
    names = [row.split("|")[1].strip() for row in rows[1:]]  # skip the header row
    assert sorted(names) == sorted(COMPONENT_NAMES)


def test_checklist_results_are_blank():
    """Results are filled in by a human tester only (rule 1: no fabrication)."""
    rows = [line for line in CHECKLIST.read_text(encoding="utf-8").splitlines() if line.startswith("| ")][2:]
    for row in rows:
        cells = [c.strip() for c in row.strip("|").split("|")]
        talkback, nvda, tester, date = cells[2:6]
        assert talkback in ("", "n/a") and nvda == "" and tester == "" and date == "", row
