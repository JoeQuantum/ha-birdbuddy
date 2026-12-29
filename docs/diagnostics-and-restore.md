# Diagnostics, installation and restore

Download diagnostics from the Bird Buddy integration entry in Home Assistant.
The export contains installed versions, telemetry/feed success times, feeder role
counts, checkpoint size, queued/dead-letter event counts and unknown action counts.
It deliberately omits account/feeder/postcard IDs, names, credentials, report tokens,
media URLs, location and raw API responses. Unknown exception names become `other`.
Diagnostics work for an unloaded entry, with version information only.

## Upgrading the Python client in 0.4.0

Let Home Assistant install the new dependency. Both `pybirdbuddy` and
`pybirdbuddy-plus` provide the `birdbuddy` module. An in-place upgrade can
leave both names in the package list. **Do not manually uninstall the old
package.** An uninstall can delete the shared files even when a package
manager still reports that `pybirdbuddy-plus` is installed.

If `ModuleNotFoundError: No module named 'birdbuddy'` follows manual cleanup,
restore the matching environment or recreate it from the pinned requirements.
Use a fresh virtual environment for standalone development. Keep the existing
integration entry so its identifiers and settings are preserved.

For a rollback, restore the full pre-upgrade backup with its matching
integration and Python environment. Version 0.3.0 can expose private media
links in state and events again.

## Choose the right recovery

| Symptom | Meaning and next step |
| --- | --- |
| Invalid credentials or expired account authentication | Use Home Assistant's reauthentication flow. It verifies the existing account UUID and preserves entity/device IDs. Social-only sign-in is not supported by this client. |
| HTTP timeout, rate limit or transient cloud failure | Allow the bounded read retry and next poll. A rate limit may include a retry delay. Changing your password does not repair a cloud outage. |
| Postcard intake repair, with working battery/state entities | Check the safe error category and queue counts. Intake storage or pagination failed; the accepted checkpoint is not advanced past an unpersisted batch. Resolve storage capacity/permissions or cloud problems first. |
| Dead-letter event count | Investigate the failing event data, then explicitly call `birdbuddy.retry_feed_items`. Re-emitted events can trigger your automations again. |
| Unknown postcard action count | Check the Bird Buddy app before retrying. A cloud action may have completed. `birdbuddy.acknowledge_postcard_retry` with `confirm: true` only permits a later separate request; it does not itself collect or identify. |
| ImportError, missing class/module, empty Python file after restore | Check the integration and dependency installation. Restore/reinstall the complete matching package and immutable client dependency, then restart. Do not erase your integration entry or change credentials to fix damaged files. |
| Stale cloud battery/state | Last Sync is the last successful cloud telemetry poll. Polling cannot force camera uploads, change solar charging behavior, or establish the device's physical state between uploads. |

## Verify a candidate artifact

From a checkout, build and check a manual-install archive:

```sh
python3 scripts/package_release.py /tmp/birdbuddy-candidate.zip --build-from .
python3 scripts/package_release.py /tmp/birdbuddy-candidate.zip
```

The archive contains `custom_components/birdbuddy/`, documentation and blueprints.
The checker requires an exact stable PyPI client pin and local branding, validates Python/JSON,
and checks required files, nonempty integration files and SHA256 hashes. Hashes
check file integrity; they do not authenticate a publisher. The build is local and
does not publish, install or change Home Assistant. HACS continues to use the
repository layout and minimum Home Assistant version declared in `hacs.json`.

For a real installation, additionally import the extracted component against its
exact supported Home Assistant runtime and installed client requirement. The
`ha_runtime_smoke.py` script performs this import check in a prepared environment;
it does not sign in or communicate with Bird Buddy. The release gate records its
matrix and archive hash separately from hardware/account canary evidence.

## Rollback checklist

- [ ] Disable automations and outbound access before restoring files.
      Stock 0.1.11 can attempt a sighting conversion during ordinary polling
      even if collection automations are off. Keep it disconnected.
- [ ] Preserve a consistent backup of configuration, recorder and all hidden
      storage. Save the latest intake and uncertain actions before restoring
      older data. Restoring an old snapshot can lose newer receipts.
- [ ] For a 0.3.0 code rollback, prefer the tested 0.2.0 component with its
      matching client. Disable calls to the insights service. For legacy
      recovery use an isolated restore. The read-only recovery patch has
      only been tested offline and disables collection and device commands.
- [ ] Check the account binding, entry and registry identities, disabled states,
      polling interval, visitor history and recorder. Compare intake checkpoints,
      pending items and action evidence together before enabling any automation.
- [ ] Review unknown actions in the app. Never clear a receipt just to retry.
      Recheck the first update and restart for missing or duplicate events.

## Preserve state during upgrades and rollback

Back up Home Assistant configuration and `.storage` before installing a candidate.
Keep the entry ID, its email-based unique ID, and device/entity registry intact.
The verified vendor account UUID is an additional config-entry field; entry version
remains 1. The new private `birdbuddy.<entry_id>.intake` store is separate from the
legacy integration's storage and contains bounded queues, checkpoints and action
receipts. Do not edit the checkpoint independently of its queue.

An older integration ignores this new store. Preserve it if temporarily reverting
code: deleting it loses deduplication and unknown-outcome protections when you
upgrade again. Rollback does not undo cloud collections, sharing, inference, or
firmware installation. Old report-token collection automations remain incompatible
with the changed cloud API even after a local rollback. Restore the old automation
configuration only when its external API behavior has been independently verified.
