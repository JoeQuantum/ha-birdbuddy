# Bird Buddy release handoff

The 0.2.0 core and 0.3.0 account insights releases have shipped. The 0.4.0
candidate addresses the [HACS review](https://github.com/hacs/default/pull/17174#pullrequestreview-6540694907).
See [release notes](docs/release-notes-0.4.0.md) and
[automation migration](docs/automation-migration.md#moving-to-040).

| Stage | Integration | Client | Release or draft branch |
| --- | --- | --- | --- |
| BB-24 core 0.2.0 | [#11](https://github.com/JoeQuantum/ha-birdbuddy/pull/11) | [#1](https://github.com/JoeQuantum/pybirdbuddy/pull/1) | [v0.2.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.2.0) |
| BB-38 optional 0.3.0 | [#12](https://github.com/JoeQuantum/ha-birdbuddy/pull/12) | [#2](https://github.com/JoeQuantum/pybirdbuddy/pull/2) | [v0.3.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.3.0) |

Verify the published PyPI client against the exact manifest pin before
releasing the integration. Keep the HACS review in draft until the release
is available.

## Evidence and next checks

The temporary read-only HA trial and offline recovery exercise are complete.
Both candidates preserved 51 entities, three devices, 12 disabled controls,
entry options and the intake checkpoint in a disposable lab restore.
The recorder passed its integrity check. The backup had no action journal
entries, so uncertain-action recovery has only synthetic coverage.

1. **Before a separately authorized home trial**, verify a readable backup
   and recovery path. Record HA and integration versions, IDs, options,
   disabled controls, automations and intake state. Test an uncovered HA
   version offline first. Keep platform upgrades separate.
2. **Core first.** Validate the real 0.1.x upgrade and any applicable legacy
   HACS migration. Check account binding, visitor images, durable delivery,
   automation compatibility, reload and restart with writes disabled.
   Stop on identity loss, duplicates, repeated authentication or stuck reads.
   Preserve evidence privately. Restore a coherent package and matching
   backup if necessary. Local rollback cannot reverse cloud actions.
3. **Physical checks remain open.** Collection, identification, sharing,
   audio, off-grid, power and firmware need a separately approved test plan.
   Make an explicit release decision before merging, tagging or deploying.
4. **Optional insights.** Back up the verified core state, then test
   `birdbuddy.get_account_insights` on demand, including partial and
   unavailable results, account isolation and unload. Keep background
   polling unchanged. Decide whether BB-30 report limitations are acceptable
   for this release. They do not block core.

Deferred work covers Smart Energy (BB-26), camera settings (BB-27),
push refresh (BB-34) and optional camera sessions (BB-36). Session validation
(BB-35) is blocked pending authorization and protocol evidence. These features
are outside both selected releases.
