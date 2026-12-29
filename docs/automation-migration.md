# Migrating postcard collection automations

The current collection workflow uses `birdbuddy_new_postcard` events and an
explicit `selection_policy: server`. It does not reproduce the old
`recognized`, `best_guess`, `mystery`, or numeric confidence policies. Review
that difference before enabling automatic collection.

## Moving to 0.4.0

Keep your existing config entry, entity IDs and event filters. Live, legacy
and backfill events keep schema version 1, IDs, species, counts and timestamps.
Update templates that read links before enabling them.

| Old reference | Replacement |
| --- | --- |
| `visitors[n].media_url` or the visitor sensor picture | Use the [matching image entity](../examples/recent_visitors.yaml) and Home Assistant's image proxy. Match `postcard_id` before using a rotating slot. |
| Event `preview_url`, `media_url`, `thumbnail_url` or nested media links | Call [get_postcard_details](postcard-events.md#size-and-complete-details) with the original account and postcard ID. Read `preview_url` or `medias` from its response. |
| Event species `icon_url` | Request details and check the corresponding species. |
| Phone notification attachment | Use the [updated example](../examples/notify_postcard.yaml) with your sensor and image entity IDs. |

Treat action responses as private. URLs can grant access until expiry.
Keep them out of traces, logs, state and events. Upgrading does not erase
older recorder rows, backups or traces. Protect those until they expire.
Review custom user automations separately. Stored blueprints and YAML
are never rewritten during an upgrade.

## Moving from 0.2.0 to 0.3.0

Keep the existing config entry, storage and automation IDs. No insight is
enabled automatically. Existing collection blueprints keep their explicit
server policy and private defaults. To request optional data, call
`birdbuddy.get_account_insights` with a response variable and the intended
account. See [yearly review examples](account-insights.md#annual-highlights-and-counts).
Handle missing fields before comparing totals. Check `get_postcard_details`
for an optional `moment` when displaying a postcard. Treat a missing highlight
as an ordinary visit. Never infer a new sighting from a ranking.

Before migrating, complete the [backup and rollback checklist](diagnostics-and-restore.md#rollback-checklist).
Keep stock 0.1.11 disconnected during recovery. Ordinary polling can attempt
a cloud write even with every collection automation disabled.

## Review each trigger before enabling actions

Inventory downloaded blueprints, YAML and UI automations, scripts, dashboard
templates and notification targets. Trace the services each rule calls, including
calls through scripts. Save the original configuration and disable old consumers
before testing replacements. Never test an account write from the trace editor.

| Previous dependency | Migration for current versions |
| --- | --- |
| `birdbuddy_new_postcard_sighting` | This event is retired. Use `birdbuddy_new_postcard` with `schema_version: 1` and `source: live`. |
| Device trigger `new_postcard` | The type stays the same. Update templates in the actions to use the new payload. |
| `trigger.event.data.postcard.id` | Read `trigger.event.data.postcard_id`. |
| `trigger.event.data.sighting` or a report token | Remove the dependency. There is no equivalent token. Review any inference or confidence rule separately. |
| `birdbuddy_new_feed_item` | This channel also includes other visit kinds. A new postcard can reach both channels with the same `event_id`. Use one trigger per intended effect. |
| Feed event `item_id`, `type`, `media_url` or `thumbnail_url` | On the new event use `postcard_id` and `kind`. Read previews from the detail response. |
| `postcard.id` or `share_media` service inputs | Use `postcard_id` or `share`. Compatibility is scheduled to end in 0.5.0. |

The [notification example](../examples/notify_postcard.yaml) listens to one
event channel. Replace the entry, feeder, image, sensor and notification service placeholders.
It reads full details even when the recorded event is compacted. Repeated polls
of the same item should produce one notification. A crash replay can send a
second notification with the same replacement tag. Check client support before
relying on tag replacement. Persist event IDs if a downstream effect needs
stronger deduplication. The collection service separately blocks a second
collection of a succeeded or uncertain postcard.

## Read details from a script

Add [the summary script](../examples/postcard_summary.yaml) to `scripts.yaml`.
Use the following action in an automation already restricted to a single
entry and feeder on live new postcards. Call the script directly so the
automation can use its response. `visit.visitor` falls back to
`Unidentified visitor` when there is no recognized name. `visit.media_count`
counts images and videos. The script sends no notification and performs
no collection.

Keep the outer automation queued. On HA 2025.1.4, a standalone script in
queued mode returns an empty response even after a successful detail read.
The read-only summary script uses parallel mode with a limit of three to
preserve its response on that release. Keep the collection blueprint queued.

```yaml
- service: script.birdbuddy_postcard_summary
  data:
    config_entry_id: "{{ trigger.event.data.config_entry_id }}"
    account_id: "{{ trigger.event.data.account_id }}"
    feeder_id: "{{ trigger.event.data.feeder_id }}"
    postcard_id: "{{ trigger.event.data.postcard_id }}"
  response_variable: visit
```

## Keep dashboard templates safe

The recent visitor sensor retains its newest-first `visitors` list and
`species` and `created_at` fields. It now includes `postcard_id` and `media_id`. A species or image may be absent.
Avoid indexing an empty list. Substitute the actual sensor entity ID in this
template and check the dashboard before and after restart.

```jinja
{% set visits = state_attr('sensor.feeder_recent_visitor', 'visitors') or [] %}
{{ (visits[0].species or 'Unidentified visitor') if visits else 'No visits' }}
```

## Check targeting and sharing

Select the account explicitly when a feeder is shared. Before identification
or collection, the integration checks the postcard's feeder against an active
owner or member role. A media URL alone cannot authorize an action. If access
has changed, refresh the account and check the selected feeder before retrying.
Sharing requires both a boolean opt-in and an affirmative server permission.
For identification followed by collection, permission is checked again between
the two writes. If the second step is uncertain, review the postcard in Bird
Buddy before acknowledging a retry. Never loop on an uncertain result.

A grouped response pauses intake at the last safe checkpoint. Allow polling to
resume from a flat response. Do not reset storage to clear the error.

## Upgrade an installed blueprint

1. Disable automations created from the old collection blueprint. Save a copy
   of their YAML so you can inspect the previous choices.
2. Re-import `custom_components/birdbuddy/blueprints/collect_postcard.yaml` from
   this repository through Home Assistant's blueprint interface. Updating the
   integration does not update a downloaded blueprint copy.
3. Create a new automation from the updated blueprint, or deliberately replace
   the old blueprint inputs. Select both the Bird Buddy account and feeder.
4. Review the new collection policy. The default, **Disabled — review the policy
   first**, makes no collection calls. Choose **Use Bird Buddy's server
   selection** only if that is the behavior you want.
5. Choose whether to identify first and request sharing. Both default to false;
   the old blueprint's `share_media: true` default is not carried forward.
6. Choose a finite queue limit, save the automation, and inspect its trace after
   a new live postcard arrives. Keep the previous automation disabled so both
   copies do not process the same feed.

Remove the old `collect_strategy`, `best_guess_confidence`, and `share_media`
blueprint inputs. They are not translated into a new policy. The service also
rejects legacy `strategy`, confidence and `sighting` fields rather than silently
changing their meaning. Equivalent service aliases for `postcard.id` and
`share_media` have a limited compatibility window; new automations should use
`postcard_id` and `share` directly.

## Queue behavior

The blueprint uses `mode: queued` with a default maximum of 20 total running and
waiting executions. Calls run in order. A failed or cancelled individual call
releases its queue slot, allowing later work to proceed.

When the limit is reached, Home Assistant logs a warning. The excess event is
not automatically retried. A trace records ordinary action failures and the
selected inputs. Review the postcard through the read-only details service
before retrying a failed or uncertain collection: the server may already have
completed it.

The automation queue is held in memory. Disabling/reloading the automation or
restarting Home Assistant can cancel waiting work. Increasing the limit does
not make that queue durable. Review your traces and recent postcards after a
restart or overflow rather than replaying collection mutations blindly.

The blueprint only accepts schema version 1, `source: live`, new-postcard events
for the selected account and feeder. Historical/backfill and collected-postcard
events do not trigger collection. Missing identity fields also prevent a call.
The original stable `event_id` remains available as
`trigger.event.data.event_id`, and is copied to `birdbuddy_event_id` in the run's
variables for tracing or custom deduplication. It is not an extra collection
service argument.

## Service contract

A collection call identifies a postcard and explicitly chooses server selection:

```yaml
service: birdbuddy.collect_postcard
data:
  config_entry_id: "YOUR_BIRD_BUDDY_CONFIG_ENTRY"
  postcard_id: "POSTCARD_ID"
  selection_policy: server
  identify: false
  share: false
```

The blueprint also forwards the event's `account_id` and `feeder_id`, plus the
selected `device_id`. All supplied targets must agree. This prevents a shared
feeder or several configured accounts from silently selecting the wrong client.

`identify: true` explicitly runs inference before collection. `share: true`
requests sharing; a sharing request is not proof of public visibility. These
choices can change server state and are never enabled by this migration itself.
No automation is installed, enabled or changed on your Home Assistant instance
by the repository's tests or development work.
