# 0.3.0 optional account insights candidate

This candidate builds on the separate [0.2.0 core migration](release-notes-0.2.0.md).
It adds `birdbuddy.get_account_insights`, a response-only action with eight
explicit resources: hardware, preferences, species, named birds, weekly recap,
yearly review, feeder report and remote connection metadata.

## December migration checks

Use the [migration checklist](migration-checklist.md) before installing.
Stock 0.1.11 can attempt a cloud write while polling. Keep it disconnected
throughout recovery. Disable legacy automations and manually replace downloaded
blueprint copies. The [automation guide](automation-migration.md) covers old
inputs, duplicate event channels, notification tags and the read-only
summary script. On HA 2025.1.4 the queued script lost its response. The
summary example limits parallel reads to three. Collection remains queued.

Translations now distinguish pending commands from active operations and
explain how to check uncertain actions. See the [locale audit](translation-audit.md).
A sanitized household restore has not yet been verified.

Report requests now reject UTC overflow and sub-microsecond precision loss.
See [observed report limits](account-insights.md#bounded-report-checks-on-december-24-2026)
before treating a returned period as exact.

## December 24 update

This draft includes the core privacy and delivery fixes through HA d9aeb71.
The client is pinned to `c66acb7b42903e76977fb47ec99bba9044e74a45`.
Annual reviews now expose the premium flag, highlights, mystery count and
fallback media. Hardware includes the feed version and owner 4K capability.
Postcard detail can include first snow or first squabble with an optional
ranking. Polling, event sizes and collection policy keep their core contracts.

Basque, Spanish and Turkish translations adapt upstream
[HA 304d92e](https://github.com/jhansche/ha-birdbuddy/tree/304d92e/custom_components/birdbuddy/translations)
and add account reauthentication, polling options, Last Sync and Repairs.
See the [release roadmap](roadmap-0.3.0.md) for remaining checks.

## Network recovery and compatibility

A 502 during sign-in or renewal does not establish bad credentials. Wait for
the next scheduled update. The client shares a cooldown across callers and
uses a fresh sign-in after an uncertain token rotation. Ordinary reads use
bounded backoff and respect Retry-After. A rejected or interrupted write
is never resent automatically. Reconcile the action in Bird Buddy first.

Forms and services use Home Assistant's active schema class on 2025.1.4,
2026.7.1 and 2026.12.3. Existing field requirements and ranges still apply.
Keep stock 0.1.11 offline during rollback. See the
[recovery checklist](diagnostics-and-restore.md#rollback-checklist).

## Using the service

Select an account and resource when calling the action. Ordinary feeder polling
does not request these resources. The adapter is created lazily, checks account
identity before and after reads, and uses bounded account/language-scoped caches.
Unload cancels and drains in-flight reads and clears cached data. Returned data
includes completeness, missing/truncated fields, availability and cache metadata.
See [account insights](account-insights.md) for parameters and examples.

Hardware metadata preserves owner/member/pending roles, explicit capabilities and
feature locks. Configured power profile and Smart Energy running profile remain
distinct. Camera quality and field of view are reported settings only. Named-bird
recognition state and nullable statistics remain explicit. Vendor reports retain
their authoritative periods; unavailable recaps do not become fabricated zero
counts. Remote connections remain account metadata and never create physical
devices.

Snapshot capability is preserved as an enum rather than interpreted through
string truthiness. A feeder-report server error is isolated to that request:
it is not cached, converted to zero visits, substituted with another period, or
treated as expired authentication. Regression tests cover these contracts.

Report requests retain sub-day instants, offsets and fractional seconds. A failed
short interval remains distinct from a successful cached report for the same day.
Summary-hour values are preserved even when their dates fall outside the report
period; they do not become visit or freshness timestamps. Synthetic regressions
cover this behavior through the SDK and HA service. Vendor empty-period semantics,
boundary inclusion and retention remain unverified.

There are no new cloud mutations, periodic jobs, entities or automatic collection
rules. Existing event/action compatibility aliases remain available through 0.3,
with removal planned for 0.4. Smart Energy writes, camera controls, push delivery
and camera sessions retain their [evidence gates](api-capabilities.md).

Repository validation uses the schema captured on 2026-12-24 and synthetic
fixtures. An earlier revision on a temporary HA 2026.11.1 instance passed Marketplace installation,
upgrade from the core candidate, lifecycle, read-only insight and token-renewal
checks. See [release validation](release-validation.md) for exact revisions and
scope. Existing-home upgrade, physical actions and vendor report-limit gates
remain open; this is a development candidate. The manifest records the exact
immutable companion revision.
The workspace release evidence records the final test counts, archive hash and
extracted-package checks; these records do not claim production deployment.

Config-entry and registry identities and the private durable-intake store remain
unchanged. Follow the [core migration guide](automation-migration.md) when coming
from 0.1.x, and preserve the intake store across a code rollback as described in
[release validation](release-validation.md).
