# Core 0.2.0 roadmap update for December 24, 2026

This update supplements the [release handoff on main](https://github.com/JoeQuantum/ha-birdbuddy/blob/main/ROADMAP.md)
and the [client roadmap](https://github.com/JoeQuantum/pybirdbuddy/blob/main/ROADMAP.md).
It applies only to the BB-24 drafts [integration #11](https://github.com/JoeQuantum/ha-birdbuddy/pull/11)
and [client #1](https://github.com/JoeQuantum/pybirdbuddy/pull/1).
The new integration pin is [9ac4a22](https://github.com/JoeQuantum/pybirdbuddy/commit/9ac4a2228af5875252e033ddf672429a36e789c3).

## Review scope

- P0 covers account and feeder selection, explicit sharing permission, durable
  intake and action recovery, mixed media, authentication and bounded controls.
  Test a permission change during both persistence and identification. An
  interrupted action must remain blocked until its outcome is reconciled.
- P1 covers the [December API comparison](api-capabilities.md), flat feed and
  backfill requests, the inventory of 167 operations and HA 2026.12.3.
  Keep 2025.1.4 as the support floor. See [validation](release-validation.md)
  and [automation migration](automation-migration.md).

## Remaining decisions

1. Review the paired drafts and the immutable dependency before integration.
   Keep the optional 0.3.0 work separate.
2. With separate authorization and a restorable backup, verify a real 0.1.x
   upgrade, registry identities, disabled controls, settings, visitor history,
   intake recovery and household automations with writes disabled.
3. Require separate approval for any live collection, sharing, inference,
   control or firmware trial. Record hardware and role evidence before claiming
   device support. A release still requires an explicit decision.
