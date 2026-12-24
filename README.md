# Bird Buddy Plus

[![Latest release](https://img.shields.io/github/v/release/JoeQuantum/ha-birdbuddy)](https://github.com/JoeQuantum/ha-birdbuddy/releases/latest)
[![Home Assistant 2025.1.4 or newer](https://img.shields.io/badge/Home%20Assistant-2025.1.4%2B-007DA5)](#compatibility-and-upgrading)
[![HACS validation](https://github.com/JoeQuantum/ha-birdbuddy/actions/workflows/hacs.yaml/badge.svg?branch=main)](https://github.com/JoeQuantum/ha-birdbuddy/actions/workflows/hacs.yaml)
[![Hassfest validation](https://github.com/JoeQuantum/ha-birdbuddy/actions/workflows/hassfest.yaml/badge.svg?branch=main)](https://github.com/JoeQuantum/ha-birdbuddy/actions/workflows/hassfest.yaml)

See who visited your Bird Buddy feeder, check its battery and get a notification
when a new postcard arrives, all in Home Assistant.

- **Watch your feeder.** See its status, charging state and latest visitor.
  Browse collected photos and videos under **Media → Bird Buddy**.
- **Automate postcards.** Send a preview to your phone or choose when to
  collect postcards. Identification and sharing are separate choices.
- **Explore your visits.** [Version 0.3.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.3.0)
  adds weekly recaps, annual highlights, named birds and feeder reports.
  Insights run on demand and add no background polling.

[Install](#installation-and-setup) · [Upgrade](#compatibility-and-upgrading) ·
[Build a dashboard](#dashboard-example) · [Try an automation](#automation-examples)

<!-- markdownlint-disable MD013 -->

| [Latest visitor and battery](examples/latest_visitor.yaml) | [Recent visits and feeder status](examples/recent_visitors.yaml) |
| --- | --- |
| ![Latest visitor card showing a Northern Cardinal and 82% battery](docs/images/latest-visitor.jpg) | ![Recent visitors card showing five visits, including an unidentified visitor, and a charging feeder](docs/images/recent-visitors.jpg) |

<!-- markdownlint-enable MD013 -->

*Home Assistant 2026.12.3 dashboard screenshots with sample data and an
AI-generated cardinal image. The card titles link to the YAML.*

## Installation and setup

**[Marketplace submission #17174](https://github.com/hacs/default/pull/17174)
is awaiting review.** Until the default listing is approved, add the repository
by link using the instructions for your Home Assistant version below.

Install **Bird Buddy Plus** from this repository, then look for **Bird Buddy**
under **Devices & Services**. This community fork of
[jhansche/ha-birdbuddy](https://github.com/jhansche/ha-birdbuddy) keeps the
original name and `birdbuddy` domain to preserve existing entry identifiers.
The two integrations cannot be installed together. Already using Bird Buddy?
[Read the upgrade steps first](#compatibility-and-upgrading).

You need a Bird Buddy account with **email and password**. Google, Facebook
and other social sign-ins are unsupported. Invited members may see fewer
fields and lack owner controls. There is no need to reset or re-pair a feeder.

### Marketplace (Home Assistant 2026.11 and newer)

HACS is built into these versions as **Settings → Marketplace**. A separate HACS
installation is no longer used. See the
[Home Assistant Marketplace guide](https://www.home-assistant.io/integrations/marketplace/).

1. Open **Settings → Marketplace → Add from link** and enter
   `https://github.com/JoeQuantum/ha-birdbuddy`.
2. Connect GitHub when prompted to allow custom repositories.
3. Install **Bird Buddy Plus** and restart Home Assistant when prompted.
4. Open **Settings → Devices & Services → Add Integration → Bird Buddy** and
   enter your Bird Buddy email and password.

Existing HACS installations migrate to Marketplace when Home Assistant upgrades.
Back up your configuration before upgrading either Home Assistant or Bird Buddy.

### HACS (Home Assistant 2025.1.4–2026.10)

1. Add `https://github.com/JoeQuantum/ha-birdbuddy` as a HACS custom repository,
   category **Integration**.
2. Install **Bird Buddy Plus** and restart Home Assistant when prompted.
3. Open **Settings → Devices & Services → Add Integration → Bird Buddy**.
4. Enter your Bird Buddy email and password.

[![Add this HACS repository](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?category=Integration&repository=ha-birdbuddy&owner=JoeQuantum)

### Manual

Copy `custom_components/birdbuddy` into your Home Assistant configuration's
`custom_components` directory, restart Home Assistant, then add Bird Buddy
through **Settings → Devices & Services**.

[![Set up Bird Buddy](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=birdbuddy)

### Account access

If your login expires, sign in again with the same Bird Buddy account.
Home Assistant checks the account ID before updating the existing entry.
You can set up an account without feeders and accept feeders later.

## Compatibility and upgrading

Bird Buddy Plus requires **Home Assistant 2025.1.4 or newer**. The v0.3.0
integration suite passed on **2025.1.4**, **2026.7.1** and **2026.12.3**.
See the [test matrix](DEVELOPMENT.md) and
[hardware and account limits](docs/hardware-and-roles.md).

**Languages** include Basque, Dutch, English, German, Spanish, Swedish and
Turkish. Some entity names, action descriptions and blueprint instructions
remain in English. Basque, Spanish and Turkish still need
[native-speaker review](docs/translation-audit.md).

Back up Home Assistant before upgrading. Keep the existing integration entry,
entity and device registries, and stored event history. A full restore from a
real household backup remains unverified.

- **From 0.2.0**, update the integration and restart Home Assistant. Keep your
  automations. Account insights stay idle until you request them.
- **From 0.1.x**, disable old collection automations first. The integration
  no longer emits `birdbuddy_new_postcard_sighting`. Review the
  [automation migration guide](docs/automation-migration.md) and reimport
  downloaded blueprints before enabling collection. The new event is
  `birdbuddy_new_postcard`. Collection requires `selection_policy: server`,
  which does not reproduce the old recognized-only, best-guess, mystery or
  confidence rules. Repairs flags deprecated inputs. Your automations are
  never rewritten automatically.

> **Rolling back from 0.3.0?** Start with the
> [rollback checklist](docs/diagnostics-and-restore.md#rollback-checklist).
> Disable automations and outbound access. Back up your configuration,
> recorder and current `.storage`, including pending work and action receipts.
> Restore [0.2.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.2.0)
> with its matching client and leave account insights calls disabled.
> **Keep stock 0.1.11 offline.** Ordinary polling can attempt to change a
> sighting even with automations disabled. Local restores cannot undo cloud changes.

## Dashboard example

The two cards above use only built-in Home Assistant cards. To try either one,
edit a dashboard, choose **Add card → Manual** and paste the linked YAML.
Replace the example entity IDs with the ones on your feeder's device page.

- [Latest visitor](examples/latest_visitor.yaml) pairs the primary image with
  the species and battery level. Keep the image entity enabled so Home Assistant
  can refresh expiring previews.
- [Recent visits](examples/recent_visitors.yaml) reads the `visitors` attribute
  of `sensor.backyard_recent_visitor`. Replace that ID inside the template too.
  The card shows up to five visits in local time and labels unknown species
  **Unidentified**.

For a carousel, enable image positions 2–5 and add those entities to a carousel
card of your choice. Third-party cards are installed separately.

## Automation examples

### Get a low battery reminder

Paste this into a new automation's YAML editor and replace
`sensor.backyard_battery`. Home Assistant posts a local notification when
the battery crosses below 20%. Further drops below 20% leave it unchanged.

```yaml
alias: Bird Buddy low battery
triggers:
  - trigger: numeric_state
    entity_id: sensor.backyard_battery
    below: 20
actions:
  - action: persistent_notification.create
    data:
      notification_id: birdbuddy_low_battery
      title: Bird Buddy battery low
      message: "Feeder battery is at {{ trigger.to_state.state }}%."
```

### Receive a weekly recap

Copy the [Monday morning automation](examples/weekly_recap.yaml) into the YAML
editor. Replace `YOUR_BIRD_BUDDY_CONFIG_ENTRY_ID` with your entry ID. To find
it, open **Developer Tools → Template** and render
`{{ config_entry_id('sensor.backyard_battery') }}` using your battery entity.

At 08:00 local time each Monday, the automation updates one Home Assistant
notification with the week Bird Buddy returned, visit count and species count.
An explicit zero displays as zero. A missing recap or count skips the update.

### Send a postcard to your phone

Use the [mobile notification automation](examples/notify_postcard.yaml).
Replace the configuration entry ID, feeder ID and `notify.mobile_app_your_phone`
with your own values. The automation reads fresh details, includes a preview
when available and handles unidentified and video-only visits. It uses a stable
notification tag and never identifies, collects or shares a postcard.
See [notification setup and delivery limits](docs/notifications.md).

## Polling and devices

Under **Settings → Devices & Services → Bird Buddy → Configure**, set the polling
interval from **1–20 minutes**, default **10**. Changes apply without restarting.
This is a cloud polling integration, not a real-time push feed.

Each accepted owner/member feeder gets a device. Newly accepted feeders and
role changes are discovered on successful account refreshes. Removed feeders
become unavailable; registry identities and user-disabled settings are retained.
Pending invitations do not create operational entities. Shared feeders need
explicit account selection for ambiguous actions.

**Last Sync** is the last successful account/feeder telemetry refresh in UTC.
The same account timestamp is shown on each of its feeders. It is not a promise
that every postcard, image or collection request succeeded: postcard processing
has independent status and Repairs. See
[diagnostics and recovery](docs/diagnostics-and-restore.md).

## Entities

<!-- markdownlint-disable MD013 -->

| Entity | Behavior |
| --- | --- |
| Battery / Charging | Reported percentage and charging state; missing values stay unknown |
| Feeder State | Reported device state; future values fall back to unknown |
| Signal Strength | Reported Wi-Fi RSSI; disabled by default |
| Audio | Owner control; omitted/unavailable when audio is explicitly unsupported |
| Off-Grid | Owner control with bounded completion checks |
| Power Profile | Owner's configured selection; disabled by default; does not infer Smart Energy's running profile |
| Recent Visitor | Latest recognized species name, or unknown for unidentified visits; selected preview image and last-five `visitors` attribute |
| Recent Visitor Image | Most recent preview image; enabled by default |
| Recent Visitor Image 2–5 | Additional recent visits; disabled by default |
| Last Sync | Account telemetry timestamp attached to each feeder |
| Update | Owner firmware availability and immediate installation with fresh preconditions and bounded monitoring |
| Temperature / Food Level | Experimental, disabled by default; missing readings stay unknown |

<!-- markdownlint-enable MD013 -->

Enable optional entities on the feeder's entity page. Hardware generations,
housings, account roles and subscription limits are documented in the
[hardware matrix](docs/hardware-and-roles.md). Schema recognition of Nook,
Ultra Frenzy or Smart Energy does not establish verified physical behavior or
subscription eligibility.

## Recent images and media browser

The recent visitor sensor exposes up to five entries with `species`, `media_url`
and `created_at`; unidentified species are null. Preview images may appear
before collection. Video-only visits remain visits; a thumbnail can be shown
when available, but a video content URL is never treated as an image.

Image entities refresh expiring media through read-only detail lookups and
bounded caching. URLs are temporary and should not be used as stable IDs or
permanent archive links. A failed refresh remains a visible failure.

Collected media is browsable under **Media → Bird Buddy**, grouped by account
and species collection. Cloud collection through the app or explicit service
is separate from downloading files. See the [local archive recipe](docs/local-archive.md)
to save every selected image and video to an explicit local destination.

## Events and delivery

`birdbuddy_new_postcard` is the collection-safe event for newly observed
`FeedItemNewPostcard` items. Its version 1 payload includes a stable `event_id`,
`source`, `config_entry_id`, `account_id`, `feeder_id`, `postcard_id`, recognized
`species`, typed `medias` and `preview_url`. Unknown attribution remains null.

Large events explicitly mark omitted detail. Call `birdbuddy.get_postcard_details`
to retrieve all selected media/species and refresh URLs without inference,
collection or sharing. See the [complete event contract](docs/postcard-events.md).

Initial setup seeds the latest baseline without firing collection events.
Subsequent pending work and checkpoints are stored per account. Delivery is
at least once: after a crash, the same event may repeat with its stable ID.
External effects need their own deduplication. The
[durable intake guide](docs/durable-intake.md) explains capacity, retention,
retry, unknown outcomes and recovery.

`birdbuddy_postcard_backfill` is separate historical delivery, never the default
collection trigger. The temporary `birdbuddy_new_feed_item` notification
adapter retains `item_id`, `type`, `created_at`, `feeder_id`, `media_url` and
`thumbnail_url`, plus the new contract. The image URL may be null, particularly
for video-only visits. The adapter and equivalent `postcard.id` / `share_media`
action aliases remain through releases **0.2 and 0.3**, with removal planned
for **0.4.0**. Legacy strategy/sighting data has no compatibility mapping.

## Actions

All supplied `config_entry_id`, `account_id`, `device_id` and `feeder_id` targets
must agree. Use an explicit account when a feeder is shared. Never choose an
account based on list order or infer feeder ownership from a media URL.

<!-- markdownlint-disable MD013 -->

| Action | Purpose |
| --- | --- |
| `birdbuddy.get_postcard_details` | Read full selected details for `postcard_id`; returns a response |
| `birdbuddy.get_account_insights` | Read selected account insights on demand; returns a response |
| `birdbuddy.identify_postcard` | Explicitly run inference; does not collect/share |
| `birdbuddy.collect_postcard` | Collect using explicit `selection_policy: server`; booleans `identify` and `share` default false |
| `birdbuddy.backfill` | Read bounded history and queue separate backfill events; no collection |
| `birdbuddy.retry_feed_items` | Retry failed event delivery; subscribed automations may act again |
| `birdbuddy.acknowledge_postcard_retry` | Explicitly permit a later retry after checking an uncertain action; performs no cloud mutation itself |

<!-- markdownlint-enable MD013 -->

The [service definitions](custom_components/birdbuddy/services.yaml) list all
fields and limits. Unknown action outcomes are retained and are not blindly
retried. Read the postcard's current state and check the Bird Buddy app before
acknowledging a retry. Read-only polling and historical replay never identify,
collect or share automatically.

### Optional account insights

In **Developer Tools → Actions**, choose `birdbuddy.get_account_insights`,
select your account and try `weekly_recap`. Scripts and automations need a
`response_variable`. This read-only action caches results for a limited time.
It creates no entities and never changes account settings.

- Use `weekly_recap`, `yearly_review` or `feeder_report` for visit statistics.
  For annual highlights, set `highlight_limit` from 1 to 24. The annual total
  already includes mystery visits.
- Use `named_birds`, `species` or `preferences` to look up individual birds,
  a species by ID or your account preferences.
- Use `hardware` for capabilities and Smart Energy status. `remote_connections`
  reads connection metadata without opening a camera session.

For first snow or a first squabble, check the optional `moment` returned by
`birdbuddy.get_postcard_details`.

All eight resources returned data in two isolated, read-only Home Assistant
sessions for the tested account. Results can vary by account, device and
subscription. Physical commands and live cloud writes remain unverified.

**Report limits.** For a custom feeder report, supply both `start` and `end`
with time zones, at most 366 days apart. Some short and historical ranges
returned GraphQL errors even with HTTP 200. Treat failed reports as unavailable.
Only an explicit count of zero means zero visits. Check the returned period
before comparing counts. Exact retention and boundary rules remain unknown.
See the [insight examples](docs/account-insights.md) and
[report limits](docs/account-insights.md#feeder-report-boundaries).

### Collect a chosen postcard

This action deliberately accepts server selection, without inference or sharing:

```yaml
service: birdbuddy.collect_postcard
data:
  config_entry_id: YOUR_BIRD_BUDDY_CONFIG_ENTRY
  postcard_id: YOUR_POSTCARD_ID
  selection_policy: server
  identify: false
  share: false
```

Read the [selection-policy evidence](docs/postcard-selection-policy.md) before
migrating a custom recognized-only, mystery or confidence-based workflow.

### Collection blueprint

The [collection blueprint](custom_components/birdbuddy/blueprints/collect_postcard.yaml)
has explicit account/device selectors and a finite queue of 20 by default.
Its initial policy is disabled pending review. Choose **Use Bird Buddy's server
selection** deliberately, then decide whether to identify or share. It accepts
only version 1 live new postcards for the selected feeder and account.

[![Import the collection blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FJoeQuantum%2Fha-birdbuddy%2Fblob%2Fmain%2Fcustom_components%2Fbirdbuddy%2Fblueprints%2Fcollect_postcard.yaml)

Queue overflow is logged as a warning; failures appear in traces. Automation
queues do not survive reloads/restarts. Installed blueprint copies are not
updated by integration updates: reimport and migrate deliberately using the
[upgrade guide](docs/automation-migration.md).

## Development and support

Report fork issues at [JoeQuantum/ha-birdbuddy](https://github.com/JoeQuantum/ha-birdbuddy/issues).
Include integration/HA versions and sanitized diagnostics, not passwords,
report tokens, private locations or signed media URLs. See
[development checks](DEVELOPMENT.md), [fixture provenance](docs/fixtures.md) and
[diagnostics and restore](docs/diagnostics-and-restore.md).

[Joe Hansche](https://github.com/jhansche) created the original integration.
[@JoeQuantum](https://github.com/JoeQuantum) maintains this community fork and
its [Python client](https://github.com/JoeQuantum/pybirdbuddy). The
[manifest](custom_components/birdbuddy/manifest.json) pins the client to an
immutable commit. Development tests use the same client version.
