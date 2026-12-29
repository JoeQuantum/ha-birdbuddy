# Bird Buddy Plus 0.4.0

## Before upgrading

Back up Home Assistant and review templates or automations that read media
links. Keep the existing integration entry. The `birdbuddy` domain, device
and entity identifiers, polling settings, event names, schema version 1
filters and five image slots stay in place.

## Private media

The visitor sensor now reports `postcard_id` and `media_id` alongside species
and time. It no longer exposes a picture or `visitors[].media_url`. Use an
[image entity](../examples/latest_visitor.yaml) or the
[visit log](../examples/recent_visitors.yaml) for Home Assistant previews.

Live, legacy and backfill events contain metadata and IDs. To retrieve
photos or videos, pass the event's postcard and entry IDs to
[`birdbuddy.get_postcard_details`](postcard-events.md#size-and-complete-details).
Its temporary links grant access until they expire. Keep them private.
The [notification example](notifications.md) uses an authenticated image
path when a matching slot is available.

Older recorder rows, automation traces and backups are retained. Protect
private HA storage, including pending deliveries. The migration does not
rewrite installed automations. The legacy feed event and equivalent action
aliases remain available through 0.4 to ease this transition.

## Setup and installation

Both sign-in forms mask the password. The package includes standard and
high-resolution icons and light and dark logos for HA versions that support
local branding. The Python client uses the separate
`pybirdbuddy-plus==0.4.0` distribution with the existing `birdbuddy` import.
Let Home Assistant manage the dependency. Manually uninstalling the old
`pybirdbuddy` package after upgrading can delete files the new client needs.
Use a clean environment for standalone Python development.

## Recovery

If recovery is necessary, restore the matching pre-upgrade backup, integration
and Python environment together. Check the registry, options and intake
checkpoint before enabling automations. Restoring 0.3.0 also restores its
previous media exposure. See the [recovery guide](diagnostics-and-restore.md).
