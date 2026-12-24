# Bird Buddy Plus reference

<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

[Setup](#setup) · [Polling](#polling-and-devices) · [Entities](#entities) ·
[Images](#recent-images-and-media-browser) · [Automations](#automation-setup) ·
[Events](#events-and-delivery) ·
[Actions](#actions) · [Insights](#optional-account-insights) ·
[Collection blueprint](#collection-blueprint)

## Setup

Follow the [installation steps](../README.md#installation-and-setup). To
install manually, copy `custom_components/birdbuddy` from the
[latest release](https://github.com/JoeQuantum/ha-birdbuddy/releases/latest)
into your configuration's `custom_components` directory and restart Home
Assistant. Add **Bird Buddy** under **Settings → Devices & Services**.

Invited accounts may see fewer fields and lack owner controls. You can
sign in before accepting a feeder. If your login expires, sign in with
the same account. You do not need to reset or re-pair the feeder.

[Version 0.3.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.3.0)
passed its integration suite on Home Assistant 2025.1.4, 2026.7.1 and
2026.12.3. The [seven languages](translation-audit.md) are Basque, Dutch,
English, German, Spanish, Swedish and Turkish. Some labels and instructions
remain in English. Basque, Spanish and Turkish await native-speaker review.

## Polling and devices

Set the polling interval under **Settings → Devices & Services → Bird Buddy →
Configure**. The default is **10 minutes**. Changes from **1 to 20 minutes**
apply without a restart. Visits appear after cloud polling, so notifications
can arrive after a bird leaves.

Home Assistant creates a device for each feeder you own or accept an
invitation to use. Account refreshes pick up new feeders and role changes.
Pending invitations create no entities. Removed feeders become unavailable
while Home Assistant retains their registry IDs and disabled settings.

**Last Sync** shows the most recent successful account telemetry refresh in
UTC. All feeders on that account share the timestamp. If a postcard or
image is missing despite a recent sync, check Repairs and
[diagnostics](diagnostics-and-restore.md).

## Entities

Enable optional entities on the feeder's entity page. Availability depends
on your [hardware, account role and subscription](hardware-and-roles.md).

| Entity | What to expect |
| --- | --- |
| Battery and Charging | Reported percentage and charging state. Missing readings stay unknown. |
| Feeder State | Current device state. Unrecognized states appear as unknown. |
| Last Sync | Account refresh time in UTC. |
| Signal Strength | Wi-Fi signal strength (RSSI). Disabled by default. |
| Recent Visitor | Latest species or unknown, a preview and up to five visits in the `visitors` attribute. |
| Recent Visitor Image | Latest preview. Enabled by default. |
| Recent Visitor Image 2–5 | Older previews. Disabled by default. |
| Temperature and Food Level | Experimental readings. Disabled by default. |
| Audio | Owner control on feeders with audio support. |
| Off-Grid | Owner control with a time limit on completion checks. |
| Power Profile | Owner's configured profile, which can differ from the active Smart Energy profile. Disabled by default. |
| Update | Owners can check firmware availability and start installation after a fresh eligibility check. Monitoring is time-limited. |

## Recent images and media browser

The `visitors` list is newest first. Each entry contains `species`,
`media_url` and `created_at`. An unidentified visitor has a null species.
Previews can appear before collection. Video-only visits use a thumbnail
when available, never a video URL as an image.

Image entities cache previews and refresh expiring URLs with read-only
lookups. URLs are temporary. To keep files, follow the
[local archive guide](local-archive.md). Collecting a postcard saves it
in Bird Buddy. Browse collected media by account and species under
**Media → Bird Buddy**.

The [visit log](../examples/recent_visitors.yaml) uses the primary image
entity for the first row. It appends `_2` through `_5` for the others. If
you renamed the image entities, adjust the `photo` and `slot` variables.
The card uses Home Assistant's image proxy so you never need to paste
temporary Bird Buddy URLs into your dashboard.

## Automation setup

Open **Developer Tools → Template** and render
`{{ config_entry_id('sensor.backyard_battery') }}` with the battery entity
from your feeder. Paste that entry ID into the
[weekly recap](../examples/weekly_recap.yaml) or
[mobile notification](../examples/notify_postcard.yaml) automation.

The weekly recap updates a single notification with the week Bird Buddy
returns. Missing counts skip the update. A reported zero displays as zero.
For phone alerts, also supply the feeder ID and your mobile notification
action. See the [notification guide](notifications.md) for details.

## Events and delivery

| Event | When to use it |
| --- | --- |
| `birdbuddy_new_postcard` | New live postcards. Filter on `schema_version: 1`, `source: live`, the account and the feeder. |
| `birdbuddy_postcard_backfill` | Historical visits requested through `birdbuddy.backfill`. Keep them separate from live collection. |
| `birdbuddy_new_feed_item` | Compatibility notifications for multiple visit types. A new postcard can also appear here with the same `event_id`. |

Use **one trigger per intended action**. Initial setup records a baseline
without firing collection events. Each account stores its own pending
events and checkpoint. Delivery is at least once. After a crash, check the
stable `event_id` against IDs you have already handled before repeating
an external action. See [delivery and retries](durable-intake.md#delivery-retries-and-limits).

The [postcard payload](postcard-events.md) includes `postcard_id`, account
and feeder identifiers, recognized `species`, typed `medias` and a
`preview_url`. Unknown feeder attribution stays null. If `details_required`
is true, request the complete details before relying on the media list.

## Actions

Select the intended account explicitly for shared feeders. All supplied
account, entry, device and feeder IDs must agree. The
[action definitions](../custom_components/birdbuddy/services.yaml) list
accepted fields and limits.

| Action | Effect |
| --- | --- |
| `birdbuddy.get_postcard_details` | Read the selected postcard's full media and species details, refresh URLs and check for an optional `moment`. |
| `birdbuddy.get_account_insights` | Read one account resource on demand. |
| `birdbuddy.identify_postcard` | Request identification without collecting or sharing. |
| `birdbuddy.collect_postcard` | Collect with `selection_policy: server`. Both `identify` and `share` default to false. |
| `birdbuddy.backfill` | Read history and queue separate historical events. |
| `birdbuddy.retry_feed_items` | Retry failed event delivery. Listening automations may run again. |
| `birdbuddy.acknowledge_postcard_retry` | Permit a later, separate retry of an uncertain action. Acknowledging does not perform the action. |

**If an action's outcome is unknown**, check the postcard in the Bird Buddy
app before acknowledging a retry. Polling and backfill do not automatically
identify, collect or share postcards.

### Optional account insights

In **Developer Tools → Actions**, choose `birdbuddy.get_account_insights`,
select your account and try `kind: weekly_recap`. In scripts and automations,
use a `response_variable`. These reads use a temporary cache and add no
entities or background polling.

- **Visit statistics** — `weekly_recap`, `yearly_review` and `feeder_report`.
  Annual totals include mystery visits. Set `highlight_limit` from 1 to 24
  for annual highlights.
- **Birds and settings** — `named_birds`, `species` and `preferences`.
  Supply a `species_id` for a single species.
- **Device information** — `hardware` and `remote_connections`. Reading
  remote connection metadata does not open a camera session.

All eight resources returned data for the tested account in two isolated,
read-only Home Assistant sessions. Other accounts, devices and subscriptions
may differ. Physical commands and live cloud writes remain unverified.

For custom reports, supply both `start` and `end` with time zones, up to
366 days apart. Some short or older ranges returned GraphQL errors
even with HTTP 200. Treat failed reports as unavailable. Check the
returned period and treat only an explicit zero as zero visits.
See [insight examples](account-insights.md) and
[report limits](account-insights.md#feeder-report-boundaries).

### Collect a chosen postcard

Use the [collection action example](automation-migration.md#service-contract)
to collect one postcard without identification or sharing. Review
[server selection](postcard-selection-policy.md) before replacing a
recognized-only, mystery or confidence-based rule. These policies have no
verified equivalent. The legacy feed notification and `postcard.id` and
`share_media` aliases remain available through 0.3, with removal planned
for 0.4.0.

### Collection blueprint

[Import the collection blueprint](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FJoeQuantum%2Fha-birdbuddy%2Fblob%2Fmain%2Fcustom_components%2Fbirdbuddy%2Fblueprints%2Fcollect_postcard.yaml)
or [inspect the YAML](../custom_components/birdbuddy/blueprints/collect_postcard.yaml).

1. Select the account and feeder. Only version 1 live new postcards for
   that pair qualify.
2. Collection starts disabled. Choose **Use Bird Buddy's server selection**
   to enable it. Identification and sharing are separate opt-ins.
3. The queue holds 20 running and waiting calls by default. Check logs for
   overflow warnings and automation traces for failures. Reloads and
   restarts can discard queued work.

Integration updates leave downloaded blueprint copies unchanged.
[Reimport and update existing automations](automation-migration.md#upgrade-an-installed-blueprint)
when replacing an older copy.

## Support

For [integration issues](https://github.com/JoeQuantum/ha-birdbuddy/issues),
include your Home Assistant and integration versions and
[sanitized diagnostics](diagnostics-and-restore.md). Leave out account
details, private locations, tokens and signed media links.

The [manifest](../custom_components/birdbuddy/manifest.json) pins the
[Python client](https://github.com/JoeQuantum/pybirdbuddy) to the commit
used by the [development tests](../DEVELOPMENT.md).
