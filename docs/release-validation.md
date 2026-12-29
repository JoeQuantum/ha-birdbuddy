# Bird Buddy release validation

## 0.4.0 candidate

The local matrix uses a clean build of the client from
[pybirdbuddy PR 3](https://github.com/JoeQuantum/pybirdbuddy/pull/3).
Repeat the matrix against the public index before releasing.
[Release notes](release-notes-0.4.0.md) cover the compatibility changes.

- Python 3.10.20 and 3.14.4 each passed 554 client tests on source, wheel and
  source distribution. Dependency, metadata, formatting and type checks passed.
- All 691 integration tests passed on each of Home Assistant 2025.1.4,
  2026.7.1 and 2026.12.3 with the local wheel. The separate 2026.12.3
  import and configuration smoke test also passed.
- HA 2026.12.3 loaded a clean candidate and restarted under a read-only
  gateway. Queries covered feed pagination, postcard details, image retrieval
  and all eight insights. No device commands or postcard writes were allowed.
  State, recorder and diagnostics checks found no signed Bird Buddy media links.
- An isolated synthetic 0.3.0 upgrade preserved registry and entry identity,
  disabled controls, interval, visitor history and device name. All five
  proxy images rendered in the visit log. HA loaded six local brand assets.
  Reauthentication, restart and full backup restoration to 0.3.0 passed.
  Both recorded event types excluded URLs and neither replayed on restart.
- On a copy of the 0.3.0 environment, HA 2026.12.3 installed the exact pin
  from a local wheel. All 23 client files matched the wheel. The upgrade,
  restart and full restore passed again. In a separate disposable environment,
  manually uninstalling `pybirdbuddy` removed all 23 files while leaving
  `pybirdbuddy-plus` metadata intact. Reinstalling the wheel restored the
  files. See [upgrade guidance](diagnostics-and-restore.md#upgrading-the-python-client-in-040).

These checks do not cover physical writes, actual phone delivery or
restoration of an existing household installation.

## Previous releases

[Home Assistant v0.2.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.2.0)
shipped on December 24 with the household migration risk disclosed. The core
assessments below predate publication. A real household restore and live
device actions remain unverified. Keep stock 0.1.11 disconnected during
recovery. The 0.3.0 insights release subsequently shipped.

## Migration and release review for 0.3.0 on December 24, 2026

**GO for isolated read-only testing. NO-GO for general release.**
An authorized, sanitized household restore and validation of the installed
automations are still missing. The three new locales need fluent review. Treat the documented short-window, precision and retention observations as limitations.

Tested HA code `d09c22abfdf2d674d96aa4608dbd968c23770203` with immutable
client `c66acb7b42903e76977fb47ec99bba9044e74a45`. The following documentation
update retains component tree `8211f96e0a4e0d1342e187a449f32df7a947ae71`.
All installed Git pins matched the manifest and requirements.

| HA | Python | Passed | Coverage | Pyright errors and warnings |
| --- | --- | ---: | ---: | ---: |
| 2025.1.4 | 3.12.13 | 682 | 95% | 0 |
| 2026.7.1 | 3.14.4 | 682 | 95% | 0 |
| 2026.12.3 | 3.14.4 | 682 | 95% | 0 |

The current HA suite emitted 13 dependency warnings. Ruff, formatting,
dependency checks and the standalone 25-module runtime smoke passed.
The client passed 554 tests at 93% coverage from source and on installed
wheels for Python 3.10.20, 3.12.13 and 3.14.4. Strict Twine checks passed.
Public introspection matched the pinned schema. All 34 client documents
validated without deprecated selections.

**Synthetic evidence.** The isolated upgrade and recovery lab preserved
17 registry rows, custom names, disabled settings, five image slots and a
420-second interval. Incomplete copies, an unavailable client, process
termination, dashboard references and pending event recovery were tested.
A simulated pending event replayed once. Successful and uncertain receipts
survived rollback. Stock 0.1.11 attempted four blocked sighting conversions.
The local patch attempted none and passed its 105 offline tests.

**Live read-only evidence.** The final lab verified sign-in, renewal, account
and registry continuity, telemetry, two disjoint feed pages, mixed-media
metadata and five decoded stills with cache hits. The parent gateway allowed
only 14 exact documents. It recorded 55 GraphQL HTTP 200 responses. Four of fourteen report requests had GraphQL errors. The default report and all eight resources succeeded. See [report checks](account-insights.md#bounded-report-checks-on-december-24-2026).

See the [household checklist](migration-checklist.md), [automation guide](automation-migration.md)
and [translation audit](translation-audit.md). The results below are historical.

## December 24, 2026 readiness check for 0.3.0

**GO for isolated read-only evaluation. NO-GO for general release.** A
restorable household upgrade and automation migration remain unverified.
The legacy rollback requires isolation. Physical actions and cloud writes
remain outside the tested scope. Native translation review and independent report range evidence remain open.

The tested integration code was `45be14d44904dd32801ff7157c1faa471881f0cb`.
The immutable client pin was `c66acb7b42903e76977fb47ec99bba9044e74a45`.
All four environments matched the installed Git revision. The final
documentation update leaves the component tree unchanged.

| Home Assistant | Python | Passed | Component coverage | Pyright errors and warnings |
| --- | --- | ---: | ---: | ---: |
| 2025.1.4 | 3.12.13 | 651 | 95% | 0 |
| 2026.7.1 | 3.14.4 | 651 | 95% | 0 |
| 2026.12.3 | 3.14.4 | 651 | 95% | 0 |

The current runtime emitted 13 dependency warnings in pytest. The separate
runtime smoke imported 25 modules and validated empty YAML. Ruff, formatting
and dependency checks passed. The client passed 554 tests with 93% coverage
and repeated the suite from installed wheels on Python 3.10.20, 3.12.13
and 3.14.4. Both distribution formats passed strict Twine checks.

Introspection matched the committed schema byte for byte. All 34 client
documents validated without deprecated selections. A separate parent
allowed only 14 exact documents, including one sign-in and one renewal.
The isolated HA child had no direct network access. Both auth operations,
telemetry, two disjoint pages, mixed media detail and five decoded stills
with cache hits passed. All eight insight resources returned data on demand. Repeating the annual review used the cache. Polling requested no insights. All 44 GraphQL responses returned HTTP 200. No optional moment appeared in the live sample.

Synthetic 502s exercised sign-in and renewal independently. The next poll
recovered without reusing an uncertain token or requesting reauthentication.
An HTTP status alone cannot identify which intermediary or server failed.

Fresh installs, paired upgrades, restarts, reloads, rollback and restore
preserved registry identities and recorder integrity. After restart, one
interrupted action remained unknown through recovery. Stock 0.1.11 tried
four sighting conversions in two offline tests. All were blocked. The
local recovery patch passed 105 tests and the offline recovery sequence.
See the [rollback checklist](diagnostics-and-restore.md#rollback-checklist).

## Earlier December 24, 2026 optional 0.3.0 refresh

All four isolated HA environments installed client
`e0159363d30b17e7d31c2509500fe9c10393270c` from Git. The manifest,
requirements and installed revision agree. Dependency checks passed.

| HA runtime | Python | Full suite | Component coverage |
| --- | --- | ---: | ---: |
| 2025.1.4 | 3.12.13 | 651 passed | 95% |
| 2026.7.1 | 3.14.4 | 651 passed | 95% |
| 2026.12.3 | 3.14.4 | 651 passed | 95% |

The current runtime emitted 13 dependency warnings. Ruff, formatting,
Pyright and an independent harness-free smoke test passed. All 25 modules
imported and the empty YAML configuration validated. Tests included upgrade,
unload and restart recovery, mixed media, isolation between accounts and
feeders, failure recovery, partial annual results and translation parity.

The client passed 541 tests on each of Python 3.10.20 and 3.14.4 from
source and again from installed wheels. Source coverage was 93%. Wheel and
source distribution contents and Twine checks passed. All 35 GraphQL
documents validated against the public schema without deprecated selections.
The schema recheck used unauthenticated introspection. No live accounts,
physical devices or household backups were used for this refresh.

See the [optional roadmap](roadmap-0.3.0.md) for outstanding release checks.
The core results and earlier development canary below are historical evidence.

## Migration and release review for 0.2.0 on December 24, 2026

**GO for isolated read-only testing. NO-GO for general release.**
An authorized, sanitized household restore and validation of the installed
automations are still missing.

Tested HA code `d9aeb71e889da264247d83deb3a11007ffbdba16` with immutable
client `6ed1f9e52e41110b68132e7d3ce455aa3f19225f`. The following documentation
update retains component tree `ad4b6a993889c48cc7726327b0d600e890921b5b`.
All installed Git pins matched the manifest and requirements.

| HA | Python | Passed | Coverage | Pyright errors and warnings |
| --- | --- | ---: | ---: | ---: |
| 2025.1.4 | 3.12.13 | 600 | 95% | 0 |
| 2026.7.1 | 3.14.4 | 600 | 95% | 0 |
| 2026.12.3 | 3.14.4 | 600 | 95% | 0 |

The current HA suite emitted 13 dependency warnings. Ruff, formatting,
dependency checks and the standalone 24-module runtime smoke passed.
The client passed 449 tests at 93% coverage from source and on installed
wheels for Python 3.10.20, 3.12.13 and 3.14.4. Strict Twine checks passed.
Public introspection matched the pinned schema. All 26 client documents
validated without deprecated selections.

**Synthetic evidence.** The isolated upgrade and recovery lab preserved
17 registry rows, custom names, disabled settings, five image slots and a
420-second interval. Incomplete copies, an unavailable client, process
termination, dashboard references and pending event recovery were tested.
A simulated pending event replayed once. Successful and uncertain receipts
survived rollback. Stock 0.1.11 attempted four blocked sighting conversions.
The local patch attempted none and passed its 105 offline tests.

**Live read-only evidence.** The final lab verified sign-in, renewal, account
and registry continuity, telemetry, two disjoint feed pages, mixed-media
metadata and five decoded stills with cache hits. The parent gateway allowed
only 6 exact documents. It recorded 33 GraphQL HTTP 200 responses with no resolver errors.

See the [household checklist](migration-checklist.md), [automation guide](automation-migration.md)
and [translation audit](translation-audit.md). The results below are historical.

## December 24, 2026 readiness check for 0.2.0

**GO for isolated read-only evaluation. NO-GO for general release.** A
restorable household upgrade and automation migration remain unverified.
The legacy rollback requires isolation. Physical actions and cloud writes
remain outside the tested scope.

The tested integration code was `3d8cfa9df8aec7dfd3bfe1838bded6d7dd21a614`.
The immutable client pin was `6ed1f9e52e41110b68132e7d3ce455aa3f19225f`.
All four environments matched the installed Git revision. The final
documentation update leaves the component tree unchanged.

| Home Assistant | Python | Passed | Component coverage | Pyright errors and warnings |
| --- | --- | ---: | ---: | ---: |
| 2025.1.4 | 3.12.13 | 584 | 95% | 0 |
| 2026.7.1 | 3.14.4 | 584 | 95% | 0 |
| 2026.12.3 | 3.14.4 | 584 | 95% | 0 |

The current runtime emitted 13 dependency warnings in pytest. The separate
runtime smoke imported 24 modules and validated empty YAML. Ruff, formatting
and dependency checks passed. The client passed 449 tests with 93% coverage
and repeated the suite from installed wheels on Python 3.10.20, 3.12.13
and 3.14.4. Both distribution formats passed strict Twine checks.

Introspection matched the committed schema byte for byte. All 26 client
documents validated without deprecated selections. A separate parent
allowed only 6 exact documents, including one sign-in and one renewal.
The isolated HA child had no direct network access. Both auth operations,
telemetry, two disjoint pages, mixed media detail and five decoded stills
with cache hits passed. On restart the feed returned one HTTP 502. The read recovered and the poll completed. The gateway recorded 33 HTTP 200 responses and one 502.

Synthetic 502s exercised sign-in and renewal independently. The next poll
recovered without reusing an uncertain token or requesting reauthentication.
An HTTP status alone cannot identify which intermediary or server failed.

Fresh installs, paired upgrades, restarts, reloads, rollback and restore
preserved registry identities and recorder integrity. After restart, one
interrupted action remained unknown through recovery. Stock 0.1.11 tried
four sighting conversions in two offline tests. All were blocked. The
local recovery patch passed 105 tests and the offline recovery sequence.
See the [rollback checklist](diagnostics-and-restore.md#rollback-checklist).

## Earlier December 24, 2026 core refresh

The 0.2.0 candidate pins client
`9ac4a2228af5875252e033ddf672429a36e789c3` in the manifest and requirements.
Each isolated HA environment reported the same installed Git revision and
passed dependency checks. The only Bird Buddy network request for the refresh
was public, unauthenticated GraphQL introspection. All account, postcard and
hardware behavior was exercised with offline data.

| HA runtime | Python | Full suite | Component coverage |
| --- | --- | ---: | ---: |
| 2025.1.4 | 3.12.13 | 584 passed | 95% |
| 2026.7.1 | 3.14.4 | 584 passed | 95% |
| 2026.12.3 | 3.14.4 | 584 passed | 95% |

Ruff, formatting, Pyright and the independent HA 2026.12.3 smoke check passed.
All 24 modules imported and empty YAML configuration validated. The client
passed 436 tests from source and installed wheels on Python 3.10.20 and 3.14.4.
Client coverage was 92% on the Python 3.12 development run. Both distribution
formats passed Twine checks. See [API capabilities](api-capabilities.md)
for the schema comparison and [roadmap](roadmap-0.2.0.md) for release gates.

The November candidate used client
`593bf8df89ef04291a79004df9bfd89c30d1889d`. The temporary HA canary below
applies only to the earlier revisions.

## Upgrade and storage checks

`tests/test_upgrade_restore.py` starts a real Home Assistant integration entry
with mocked network boundaries and a premodern version-1/email-based identity.
It uses real Home Assistant device/entity registries and temporary private
`Store` files. Setup, unload, setup again and `async_reload` preserve:

- Config-entry ID, email unique ID, user title, options and existing data.
- Device ID, user device name, existing entity IDs and user-disabled settings.
- The added authenticated account UUID without increasing entry version.
- Historical processed identities, a pending event and the accepted checkpoint.
- A recorded uncertain mutation outcome, which continues to block repetition.
- An action interrupted by real entry unload: its caller is cancelled, the
  outcome stays unknown on disk, and setup/reload does not replay it.

The focused upgrade test and five package integrity tests pass on the exact
minimum, modern and current HA/client environments. Runtime checks use the
installed immutable client, without a source-path dependency override.
A separate shutdown regression checks that cancelled work from an unloaded
coordinator cannot write over a newly loaded coordinator's store.

The upgrade test exercises a premodern-shaped entry, not a real historical
account session. Its rollback interval leaves the integration unloaded and
preserves the new store before loading current code again. A separate
filesystem smoke restores the actual premodern integration source and then the
candidate while leaving `.storage` untouched. Historical cloud API operations
are not executed or claimed to work after rollback.

## Artifact checks

The local build includes the component, translations, Repairs, collection
blueprint, migration and support documentation, notification example and offline
archive/verification scripts. `scripts/package_release.py` validates required
nonempty files, Python syntax, JSON, immutable dependency pin and every file's
SHA256. Its deterministic ZIP can be rebuilt for a reproducibility comparison.

Extracted-artifact validation imports every integration module from the
extraction directory under the exact current HA runtime. It checks each module's
resolved path and the installed client's direct-URL commit metadata; importing
the source checkout by accident does not count. The result, archive path and
SHA256 are recorded alongside the candidate artifact, outside this document
so embedding a checksum does not change the package it describes.

The final archive must be rebuilt and rechecked whenever a packaged file changes.
Run the complete compatibility matrix against the same final client pin before
publication. The [development matrix](../DEVELOPMENT.md) identifies exact HA,
Python and harness versions; full-suite results belong in the final release
record in addition to this focused smoke evidence.

## Rollback procedure and limits

**Keep stock 0.1.11 offline.** Polling can trigger a sighting conversion.
Use the [rollback checklist](diagnostics-and-restore.md#rollback-checklist)
before selecting a recovery version.

1. Stop collection automations and back up the complete HA configuration and
   `.storage` before installing the candidate.
2. For a code rollback, stop Home Assistant, restore the complete chosen
   integration directory and its matching client dependency, then restart.
   Do not merge individual old/new Python files or remove the config entry.
3. Keep the new private `birdbuddy.<entry_id>.intake` file. Older code does not
   use it. Removing it loses durable deduplication and uncertain-action evidence
   when upgrading again. Keep its checkpoint and queue together.
4. Restore registry/config files only from a coordinated backup. An older
   backup cannot undo effects that already happened in Bird Buddy or another
   notification/archive system.
5. On re-upgrade, verify the original entry/account identities and inspect
   pending/dead-letter/unknown-action diagnostics before resuming automations.

Code rollback cannot reverse cloud collection, sharing, inference or firmware.
It cannot restore compatibility with an API that changed independently. The
old report-token collection automation must remain disabled unless its external
behavior has separately been verified. Reverting code is not an instruction to
replay unknown cloud actions.

## Temporary HA and Marketplace canary

On 2026-11-13, a separate localhost-only HA 2026.11.1 development instance
installed the core candidate through the built-in Marketplace at integration
revision `034ce58238b6a0021366a06cb7a9683a7ef1cd6a`, with the exact core client
pin above. Marketplace then upgraded it to optional integration revision
`e69816f886b21229a2cd311858e1953a5a9519e0`, with client
`80574d823c5c7e32f711c2ff9dfb77737c386110`. Installed component files were compared
byte-for-byte with both Git revisions before use.

A real email/password account completed setup, telemetry and postcard intake.
Both candidates passed reload/unload/re-enable, full process restart, diagnostics,
postcard details, collection browsing, media resolution, image retrieval and
recorder-history checks. The core-to-optional upgrade preserved the entry,
device/entity registry identities, disabled controls and durable intake. Real
token renewal succeeded through each HA coordinator without another password
sign-in. The lab cleared only the in-memory access token to trigger that check.

All eight optional insight resources were exercised through HA's response-only
service, including typed unavailable recap handling, cache reuse and rejection
of invalid requests before cloud access. A historical short report still returned
a vendor error; it remained separate from a successful cached full-day report and
did not invalidate account telemetry or trigger reauthentication.

The lab blocked all Bird Buddy mutations except authentication exchanges, disabled
control entities and configured no collection automations. No hardware or
postcard action was tested. Private account data, credentials and raw responses
are excluded from public evidence. The temporary runtime is a macOS development
environment and is not a production installation.

HA 2026.11 replaces HACS with the built-in
[Marketplace](https://www.home-assistant.io/integrations/marketplace/). This run
validates that current install path. It does not validate a legacy HACS-to-
Marketplace migration with existing user data.

## November offline review

The follow-up PR review fixed three shared failure paths: account shutdown now
cancels and drains Media Browser reads; core service errors omit raw backend
payloads and exception chains; firmware authentication failures start
reauthentication immediately instead of consuming the progress retry budget.
Firmware monitoring still preserves the last reported server progress and does
not imply that the physical update stopped.

Fifteen regression cases reproduce these failures using mocked network responses,
including collection and identification failures before any mutation. These
changes follow the exact live-tested revisions above and are validated offline;
no additional Bird Buddy requests or physical actions were performed for this
review.

## Remaining release gates

The existing home installation still needs backup, actual 0.1.x upgrade and
household-specific lifecycle/automation validation. Physical device actions,
collection/sharing, firmware success, supported Smart Energy/camera behavior and
vendor report availability limits remain unverified. Read-only cloud and lab
evidence does not satisfy those gates. See the
[hardware evidence matrix](hardware-and-roles.md).

This workflow prepares a reviewable candidate only. Publishing a release,
pushing a tag, merging changes or installing it on the user's HA instance is
outside these smoke checks.
