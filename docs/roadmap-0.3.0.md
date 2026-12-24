# Optional insights roadmap for December 24, 2026

The [integration draft](https://github.com/JoeQuantum/ha-birdbuddy/pull/12)
and [client draft](https://github.com/JoeQuantum/pybirdbuddy/pull/2) build on
[stable 0.2.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.2.0).
Both drafts target `main`. Check the immutable client pin again if either
dependency moves.

## Included in the drafts

- BB-38 keeps all eight resources on demand with bounded, isolated reads.
  The [automation guide](automation-migration.md) covers upgrading.
- BB-30 preserves fractional timestamps, offsets and summary-hour dates.
  Tests isolate failed periods and feeders, including later recovery.
  Annual unknown visits count toward total visits only once.
- The [API comparison](api-capabilities.md) covers annual highlights,
  moments and read-only feed, video and power metadata.

## Open before release

1. Review the [migration and live checks](release-validation.md). Verify the actual
   household upgrade and rollback from a coherent backup only with approval.
   Check registry identities, disabled controls, intake history and automations.
2. Use the [observed report limits](account-insights.md#bounded-report-checks-on-december-24-2026).
   Confirm boundary inclusion, minimum duration, timezone rules,
   empty-period behavior and retention with independent evidence. Keep the
   documented limits if these remain unresolved. Review the new translations
   with native speakers before publication.
3. BB-26/27 require hardware and role evidence for controls. BB-34 needs
   routing, replay and reconnect evidence beyond a heartbeat. BB-35/36 need
   authorization, protocol verification and reliable session cleanup.
   Power and camera writes, push and streaming remain deferred.
