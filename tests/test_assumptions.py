from pathlib import Path

import pytest
import yaml
from django.conf import settings

from core.assumptions import REQUIRED_KEYS, AssumptionsError, load_assumptions


def test_settings_assumptions_loaded():
    assert isinstance(settings.ASSUMPTIONS, dict)


@pytest.mark.parametrize("key", REQUIRED_KEYS)
def test_every_required_key_exists(key):
    assert key in settings.ASSUMPTIONS, f"config/assumptions.yaml is missing {key}"


def test_settings_match_file():
    on_disk = yaml.safe_load(Path(settings.ASSUMPTIONS_FILE).read_text(encoding="utf-8"))
    assert settings.ASSUMPTIONS == on_disk


def test_values_from_build_prompt():
    a = settings.ASSUMPTIONS
    assert a["languages_mvp"] == ["en", "tw", "dag"]
    assert a["languages_phase2"] == ["ee", "gaa", "dga"]
    assert a["ussd_max_chars"] == 160
    assert a["ussd_idle_timeout_seconds"] == 60
    assert a["page_weight_budget_kb"] == 300
    assert a["channel_cost_cap_ghs_per_learner_month"] == 10
    assert a["inactivity_days"] == 7
    assert a["min_subgroup_n"] == 10
    assert a["pilot_mode"] is True


def test_every_key_has_a_source_comment():
    """Rule 7: each value carries a comment naming its source or 'assumption'."""
    for line in Path(settings.ASSUMPTIONS_FILE).read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        assert "#" in line, f"No source/assumption comment on: {line}"


def test_missing_key_fails_loudly(tmp_path):
    bad = tmp_path / "assumptions.yaml"
    bad.write_text("languages_mvp: [en]\n", encoding="utf-8")
    with pytest.raises(AssumptionsError, match="missing keys"):
        load_assumptions(bad)


def test_missing_file_fails_loudly(tmp_path):
    with pytest.raises(AssumptionsError, match="not found"):
        load_assumptions(tmp_path / "nope.yaml")
