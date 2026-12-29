# Bird Buddy Plus

[![Latest release](https://img.shields.io/github/v/release/JoeQuantum/ha-birdbuddy)](https://github.com/JoeQuantum/ha-birdbuddy/releases/latest)
[![Home Assistant 2025.1.4 or newer](https://img.shields.io/badge/Home%20Assistant-2025.1.4%2B-007DA5)](#installation-and-setup)
[![HACS validation](https://github.com/JoeQuantum/ha-birdbuddy/actions/workflows/hacs.yaml/badge.svg?branch=main)](https://github.com/JoeQuantum/ha-birdbuddy/actions/workflows/hacs.yaml)
[![Hassfest validation](https://github.com/JoeQuantum/ha-birdbuddy/actions/workflows/hassfest.yaml/badge.svg?branch=main)](https://github.com/JoeQuantum/ha-birdbuddy/actions/workflows/hassfest.yaml)

See who visited your feeder, check the battery and get postcard notifications
in Home Assistant. [Account insights](docs/account-insights.md) bring weekly
recaps, annual highlights and named birds to your automations.

<!-- markdownlint-disable MD013 -->

| [Latest visitor · YAML](examples/latest_visitor.yaml) | [Visit log · YAML](examples/recent_visitors.yaml) |
| --- | --- |
| ![A Northern Cardinal with feeder status and battery over the photo](docs/images/latest-visitor.jpg) | ![Five visits with thumbnails, species and local times](docs/images/recent-visitors.jpg) |

<!-- markdownlint-enable MD013 -->

*Home Assistant dashboard with sample data and AI-generated bird images.*

## Installation and setup

You'll need **Home Assistant 2025.1.4+** and a Bird Buddy **email and password**.
Social sign-in is unsupported. Already using Bird Buddy?
[Check the upgrade steps](#upgrading) before installing.

While the [Marketplace listing](https://github.com/hacs/default/pull/17174)
is under review, add `https://github.com/JoeQuantum/ha-birdbuddy` directly.

- **2026.11 and newer** — Open **Settings → Marketplace → Add from link**.
  Paste the URL and connect GitHub if prompted.
- **2025.1.4–2026.10** — [Add the HACS repository](https://my.home-assistant.io/redirect/hacs_repository/?category=Integration&repository=ha-birdbuddy&owner=JoeQuantum)
  or add the URL as a custom repository of type **Integration**.

Install **Bird Buddy Plus** and restart Home Assistant. Go to
**Settings → Devices & Services → Add Integration**, choose [**Bird Buddy**](https://my.home-assistant.io/redirect/config_flow_start/?domain=birdbuddy)
and sign in. Browse collected photos and videos under **Media → Bird Buddy**.

## Dashboard

Choose **Add card → Manual** and paste either YAML example above. Replace the
`backyard` entity IDs with those from your feeder.

- **Latest visitor** shows the species, feeder status and battery. Tap the
  expand icon to open the photo. The card hides until a preview is available.
- **Visit log** shows up to five visits in local time (AM/PM). Enable
  **Recent Visitor Image 2–5** for earlier photos. A bird icon marks visits
  without a preview.

## Automations

Copy an example into the automation YAML editor and replace its placeholders.

- [Low battery](examples/low_battery.yaml) posts a reminder below 20%.
- [New postcard](examples/notify_postcard.yaml) sends a preview to your phone
  when available. [Setup guide](docs/notifications.md)
- [Monday recap](examples/weekly_recap.yaml) shows visits and species at
  8:00 AM local time. [Find your entry ID](docs/reference.md#automation-setup)

## Upgrading

Back up Home Assistant first. This fork keeps the **Bird Buddy** name and
`birdbuddy` domain to preserve existing entries. It cannot run alongside
the original integration.

**Upgrading to 0.4.0** keeps your entries and entity IDs. Replace templates
that read media links from sensors or events with [image entities or the
postcard action](docs/automation-migration.md#moving-to-040).
From 0.1.x, disable old collection automations before upgrading.

## Help and reference

[Entities and actions](docs/reference.md) ·
[Collection blueprint](docs/reference.md#collection-blueprint) ·
[Changelog](CHANGELOG.md) · [Tested versions](DEVELOPMENT.md) · [Languages](docs/translation-audit.md) ·
[Report an issue](https://github.com/JoeQuantum/ha-birdbuddy/issues)

Maintained by [@JoeQuantum](https://github.com/JoeQuantum). Based on
[Joe Hansche's original integration](https://github.com/jhansche/ha-birdbuddy).
