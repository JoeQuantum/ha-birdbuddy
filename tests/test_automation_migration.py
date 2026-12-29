"""Exercise migrated HA automations and scripts with a synthetic Bird Buddy client."""

from pathlib import Path
from typing import Any, cast

from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.template import Template
from homeassistant.setup import async_setup_component
from homeassistant.util.yaml import load_yaml
import pytest

from custom_components.birdbuddy import _setup_services
from custom_components.birdbuddy.const import (
    EVENT_NEW_FEED_ITEM,
    EVENT_NEW_POSTCARD,
    EVENT_NEW_POSTCARD_SIGHTING,
    EVENT_POSTCARD_BACKFILL,
)
from tests.coordinator_helpers import (
    accounts_factory as accounts_factory,
    card,
    hass_config_dir as hass_config_dir,
    hass_storage as hass_storage,
    isolated_storage_directory as isolated_storage_directory,
)
from tests.fixtures import load_fixture

EXAMPLES = Path(__file__).parents[1] / "examples"


async def _notify(hass, account):
    """Use the actual HA detail service with a local notification capture."""
    _setup_services(hass)
    messages = []

    async def capture(call):
        messages.append(dict(call.data))

    hass.services.async_register("notify", "mobile_app_your_phone", capture)
    config = cast(dict[str, Any], load_yaml(str(EXAMPLES / "notify_postcard.yaml")))
    config["trigger"][0]["event_data"].update(
        config_entry_id=account.entry.entry_id, feeder_id="feeder-a"
    )
    assert await async_setup_component(hass, "automation", {"automation": [config]})
    await hass.async_start()
    await hass.async_block_till_done()
    return messages


async def test_one_notification_across_compatibility_events_and_repeated_poll(
    hass, accounts_factory
):
    """Two event channels for one visit must feed only one notification rule."""
    account = accounts_factory()
    messages = await _notify(hass, account)
    events = []
    for name in (EVENT_NEW_FEED_ITEM, EVENT_NEW_POSTCARD):
        hass.bus.async_listen(name, events.append)
    await account.poll()
    account.snapshot = [card()]
    await account.poll()
    await account.poll()
    await hass.async_block_till_done()
    assert sorted(e.event_type for e in events) == sorted(
        [EVENT_NEW_FEED_ITEM, EVENT_NEW_POSTCARD]
    )
    assert len(messages) == 1
    account.client.get_feed_item.assert_awaited_once_with("card-a")
    canonical = next(e for e in events if e.event_type == EVENT_NEW_POSTCARD)
    assert messages[0]["data"]["tag"] == canonical.data["event_id"]
    assert "image" not in messages[0]["data"]  # No matching carousel entity.
    assert "https:" not in str(messages)
    # Crash replay can deliver a second message. Replacement uses the same tag.
    hass.bus.async_fire(EVENT_NEW_POSTCARD, dict(canonical.data))
    await hass.async_block_till_done()
    assert len(messages) == 2
    assert messages[0] == messages[1]
    account.assert_no_mutations()


async def test_notification_filters_unsafe_or_unrelated_events(hass, accounts_factory):
    """A stale, incomplete or unrelated payload cannot cause even a detail read."""
    account = accounts_factory(snapshot=[card()])
    messages = await _notify(hass, account)
    data = {
        "config_entry_id": account.entry.entry_id,
        "account_id": "account-a",
        "feeder_id": "feeder-a",
        "postcard_id": "card-a",
        "event_id": "event-a",
        "source": "live",
        "schema_version": 1,
        "kind": "FeedItemNewPostcard",
    }
    for event in (
        EVENT_NEW_FEED_ITEM,
        EVENT_NEW_POSTCARD_SIGHTING,
        EVENT_POSTCARD_BACKFILL,
    ):
        hass.bus.async_fire(event, data.copy())
    for override in (
        {"source": "backfill"},
        {"schema_version": 2},
        {"kind": "FeedItemCollectedPostcard"},
        {"config_entry_id": "other-entry"},
        {"feeder_id": "other-feeder"},
        {"event_id": " "},
        {"postcard_id": None},
        {"account_id": ""},
    ):
        hass.bus.async_fire(EVENT_NEW_POSTCARD, data | override)
    for field in ("event_id", "postcard_id", "account_id"):
        hass.bus.async_fire(
            EVENT_NEW_POSTCARD, {k: v for k, v in data.items() if k != field}
        )
    await hass.async_block_till_done()
    account.client.get_feed_item.assert_not_called()
    assert not messages
    account.assert_no_mutations()


async def test_failed_detail_read_does_not_notify_or_block_next_visit(
    hass, accounts_factory
):
    """The automation can recover on the next visit without retrying a write."""
    account = accounts_factory()
    messages = await _notify(hass, account)
    await account.poll()
    mocked = account.client.get_feed_item
    read = mocked.side_effect
    mocked.side_effect = HomeAssistantError("Synthetic detail failure")
    account.snapshot = [card()]
    await account.poll()
    await hass.async_block_till_done()
    mocked.assert_awaited_once_with("card-a")
    assert not messages
    mocked.side_effect = read
    account.snapshot.insert(0, card("card-b"))
    await account.poll()
    await hass.async_block_till_done()
    assert len(messages) == 1
    mocked.assert_awaited_with("card-b")
    account.assert_no_mutations()


@pytest.mark.parametrize(
    ("fixture", "visitor", "count"),
    [
        ("postcard_complete.json", "Northern Cardinal", 3),
        ("postcard_video_only.json", "Unidentified visitor", 1),
    ],
)
async def test_script_returns_summary_from_scoped_details(
    hass, accounts_factory, fixture, visitor, count
):
    """Return selected fields only through HA's actual script response API."""
    item = load_fixture(fixture)
    account = accounts_factory(snapshot=[item])
    _setup_services(hass)
    scripts = cast(dict[str, Any], load_yaml(str(EXAMPLES / "postcard_summary.yaml")))
    assert await async_setup_component(hass, "script", {"script": scripts})
    await hass.async_start()
    await hass.async_block_till_done()
    data = {
        "config_entry_id": account.entry.entry_id,
        "account_id": "account-a",
        "feeder_id": item["feeder"]["id"],
        "postcard_id": item["id"],
    }
    result = await hass.services.async_call(
        "script",
        "birdbuddy_postcard_summary",
        data,
        blocking=True,
        return_response=True,
    )
    assert result == {
        "visitor": visitor,
        "media_count": count,
        "created_at": item["createdAt"].replace(".000Z", "+00:00"),
    }
    with pytest.raises(HomeAssistantError):
        await hass.services.async_call(
            "script",
            "birdbuddy_postcard_summary",
            data | {"account_id": "other"},
            blocking=True,
            return_response=True,
        )
    account.client.get_feed_item.assert_awaited_once_with(item["id"])
    account.assert_no_mutations()


@pytest.mark.parametrize(
    ("visits", "expected"),
    [
        (None, "No visits"),
        ([], "No visits"),
        ([{"species": None}, {"species": "Older"}], "Unidentified visitor"),
        ([{"species": "Newest"}, {"species": "Older"}], "Newest"),
    ],
)
async def test_dashboard_migration_template(hass, visits, expected):
    """Render the documented dashboard template with HA's real state helpers."""
    guide = (EXAMPLES.parent / "docs/automation-migration.md").read_text()
    template = guide.split("```jinja\n", 1)[1].split("```", 1)[0]
    if visits is not None:
        hass.states.async_set(
            "sensor.feeder_recent_visitor", "unknown", {"visitors": visits}
        )
    assert Template(template, hass).async_render() == expected
