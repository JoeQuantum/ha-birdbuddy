"""Validate localized HA resources against the integration's runtime contracts."""

import json
from pathlib import Path
import re

from birdbuddy.feeder import FeederState, MetricState, PowerProfile
from homeassistant.helpers.translation import async_get_translations
import pytest

from custom_components.birdbuddy.const import (
    DEFAULT_POLLING_INTERVAL,
    DOMAIN,
    EVENT_NEW_POSTCARD,
    LEGACY_ALIASES_REMOVE_IN,
    MAX_POLLING_INTERVAL,
    MIN_POLLING_INTERVAL,
    TRIGGER_TYPE_POSTCARD,
)

ROOT = Path(__file__).parents[1] / "custom_components" / DOMAIN
TRANSLATIONS = sorted((ROOT / "translations").glob("*.json"))


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        assert key not in result, f"Duplicate translation key {key}"
        result[key] = value
    return result


def _read(path):
    return json.loads(
        path.read_text(encoding="utf-8"), object_pairs_hook=_unique_object
    )


def _flatten(data, prefix=""):
    for key, value in data.items():
        path = prefix + key
        if isinstance(value, dict):
            yield from _flatten(value, path + ".")
        else:
            yield path, value


def test_canonical_strings_match_english_and_client_states():
    """Reject missing enum translations and divergence from English source copy."""
    canonical = _read(ROOT / "strings.json")
    english = dict(_flatten(_read(ROOT / "translations/en.json")))
    for key, value in _flatten(canonical):
        if not value.startswith("[%key:"):
            assert english[key] == value, key
    entities = canonical["entity"]
    assert set(entities["sensor"]["feeder_state"]["state"]) == {
        state.value.lower() for state in FeederState
    }
    assert set(entities["select"]["power_profile"]["state"]) == {
        mode.value.lower() for mode in PowerProfile if mode != PowerProfile.UNKNOWN
    }
    assert set(entities["sensor"]["metric_state"]["state"]) == {
        state.value.lower() for state in MetricState if state != MetricState.UNKNOWN
    }


@pytest.mark.parametrize("path", TRANSLATIONS, ids=lambda p: p.stem)
async def test_localized_ha_resources(hass, path):
    """Check the actual HA loader, machine-readable migration text and labels."""
    locale = await hass.async_add_executor_job(_read, path)
    canonical = await hass.async_add_executor_job(_read, ROOT / "strings.json")
    expected = dict(_flatten(canonical))
    actual = dict(_flatten(locale))
    assert actual.keys() == expected.keys()
    for key, value in actual.items():
        placeholders = sorted(re.findall(r"\{[^{}]+\}", expected[key]))
        assert sorted(re.findall(r"\{[^{}]+\}", value)) == placeholders, key
    for category, values in locale.items():
        loaded = await async_get_translations(hass, path.stem, category, [DOMAIN])
        for key, value in _flatten(values, f"component.{DOMAIN}.{category}."):
            assert value.strip() and "[%key:" not in value
            assert loaded[key] == value, key

    steps = locale["config"]["step"]
    assert steps["user"]["data"] == steps["reauth_confirm"]["data"]
    entities = locale["entity"]
    assert entities["sensor"]["metric_state"] == entities["select"]["metric_state"]
    assert locale["device_automation"]["trigger_type"][TRIGGER_TYPE_POSTCARD]
    interval = locale["options"]["step"]["init"]["data_description"]["polling_interval"]
    assert [int(i) for i in re.findall(r"\d+", interval)] == [
        MIN_POLLING_INTERVAL,
        MAX_POLLING_INTERVAL,
        DEFAULT_POLLING_INTERVAL,
    ]

    issues = locale["issues"]
    legacy = issues["legacy_postcard_contract"]["description"]
    aliases = issues["deprecated_postcard_aliases"]["description"]
    for text in (legacy, aliases):
        assert text.count("selection_policy: server") == 1
    assert EVENT_NEW_POSTCARD in legacy and "postcard_id" in legacy
    for name in (
        "postcard.id",
        "postcard_id",
        "share_media",
        "share",
        "0.2",
        "0.3",
        "0.4",
    ):
        assert re.search(rf"\b{re.escape(name)}\b", aliases), name
    rendered = aliases.format(removal_version=LEGACY_ALIASES_REMOVE_IN)
    assert rendered.count(LEGACY_ALIASES_REMOVE_IN) == 1
    intake = issues["postcard_intake"]["description"]
    assert intake.format(error_type="NoResponseError").count("NoResponseError") == 1
