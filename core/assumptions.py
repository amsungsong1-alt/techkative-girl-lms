"""Load config/assumptions.yaml once at startup.

Every ASSUMPTION/PROXY value used by the LMS lives in that file (CLAUDE.md rule 7). Settings call
``load_assumptions()`` and expose the result as ``settings.ASSUMPTIONS``. A missing file or key stops
startup rather than letting a view fall back to a hidden default.
"""

from pathlib import Path

import yaml

# Keys that must exist. Later prompts add keys here and to the YAML file in the same commit.
REQUIRED_KEYS = (
    "languages_mvp",
    "languages_phase2",
    "ussd_max_chars",
    "ussd_idle_timeout_seconds",
    "page_weight_budget_kb",
    "channel_cost_cap_ghs_per_learner_month",
    "inactivity_days",
    "min_subgroup_n",
    "pilot_mode",
)


class AssumptionsError(RuntimeError):
    """Raised when config/assumptions.yaml is missing, malformed or incomplete."""


def load_assumptions(path: Path) -> dict:
    try:
        data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise AssumptionsError(f"Assumptions file not found: {path}") from exc
    if not isinstance(data, dict):
        raise AssumptionsError(f"Assumptions file must be a mapping: {path}")
    missing = [key for key in REQUIRED_KEYS if key not in data]
    if missing:
        raise AssumptionsError(f"Assumptions file {path} is missing keys: {', '.join(missing)}")
    return data
