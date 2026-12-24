# Optional account insights

`birdbuddy.get_account_insights` reads optional vendor data when explicitly called.
It requires a response variable in a script or automation; Developer Tools can
show the returned response directly. It creates no entities, background polling,
remote connections, or mutations. Ordinary feeder polling never requests these
insights.

```yaml
- action: birdbuddy.get_account_insights
  data:
    kind: weekly_recap
    config_entry_id: YOUR_BIRD_BUDDY_CONFIG_ENTRY_ID
  response_variable: birdbuddy_recap
```

Select one configured account with `config_entry_id` or its vendor `account_id`.
Every supplied selector must agree. Multiple accounts require unambiguous routing,
including shared feeders. The service checks the account before and after the
read and refuses a response if the account was unloaded, reloaded, or changed.
Authentication failures start the selected account’s reauthentication flow.

| `kind` | Selected data | Additional parameters | Cache |
| --- | --- | --- | --- |
| `hardware` | Owner/member/pending roles, hardware/capabilities, explicit locks, premium role/type/active flag, configured profile, Smart Energy running state/profile, owner video quality/camera field of view | Optional `limit` | 5 minutes |
| `preferences` | Ignored species IDs and mystery-visitor preference | Optional `limit` | 5 minutes |
| `species` | Stable species ID, localized/scientific name, taxonomy, icon and selected exact-species name flags | Required `species_id`; omit `limit` | 24 hours |
| `named_birds` | Individual IDs/nicknames, recognition state, relationship/personality, species, vendor visit statistics and sample thumbnails | Optional `limit` | 15 minutes |
| `weekly_recap` | Vendor-selected ISO week/year, visit/observation counts, daily/feeder/species summaries, mystery visits and streaks | Optional `limit` | 1 hour |
| `yearly_review` | Vendor-selected year, counts/percentiles, monthly/species and individual-bird summaries, mystery visits and highlights | Optional `limit`, `highlight_limit` | 1 hour |
| `feeder_report` | Account or selected feeder report, authoritative period and visit metrics | Optional `feeder_id`, paired `start`/`end`, `limit` | 1 hour |
| `remote_connections` | Expiring remote connection metadata, tier/type and connected/unlocked flags | Optional `limit` | 5 minutes |

`limit` is an integer from 1 to 100, defaulting to 50 for list resources. It bounds
selected nested lists locally; these API fields offer no page cursor. Explicit
`limit` is rejected for a single-species lookup. Unused parameters are rejected:
`species_id` is only for `species`; `feeder_id`, `start`, and `end` are only for
`feeder_report`. There is no device selector or arbitrary user-ID input.

### Annual highlights and counts

```yaml
- action: birdbuddy.get_account_insights
  data:
    kind: yearly_review
    config_entry_id: YOUR_BIRD_BUDDY_CONFIG_ENTRY_ID
    highlight_limit: 6
  response_variable: birdbuddy_year
```

Only `yearly_review` accepts `highlight_limit`, an integer from 1 to 24.
The server defaults to 24. This parameter selects the maximum number of
`data.mediaHighlights` and participates in the cache key. The local `limit`
can truncate that result further. Check `complete` and `truncated_fields`.

Read `data.accountInfo.isPremium` as returned. In `data.speciesVisitStats`,
`mysteryVisitorVisitCount` already contributes to `generalVisitStats.totalVisits`.
Adding it again double-counts visits. Unknowns are excluded from distinct species.
`mysteryVisitor.medias` may contain recent fallback photos or a cover from another
year. Retain their original dates. An empty list, missing field, zero count,
unavailable report and failed request each carry different information.

### Feed and camera metadata

`hardware` returns `data.settings.feedVersion`. A premium inbox can group
postcards, but intake and backfill continue requesting a flat feed. Only owner
records can supply `video4kQualitySupported`. Treat this boolean separately
from the selected `videoQuality`, including `K_4`. Unknown enum values remain
visible. No camera control or subscription entitlement is inferred.

### Feeder report boundaries

#### Bounded report checks on December 24, 2026

Two isolated HA sessions requested 15 and 14 reports respectively through
the approved read-only gateway. Six requests in the first session and four
in the second returned GraphQL errors over HTTP 200. The default account
report and all eight insight resources succeeded in both sessions. The
second session stopped further range probes after three consecutive errors.

| Test | Observation | Interpretation |
| --- | --- | --- |
| Same hour in UTC and UTC+05:30 | The reported bounds and totals agreed in both sessions. Repeating the identical request used the cache. | This checks the chosen instants. It does not establish the vendor's daily timezone. |
| Short windows | A centered ten-minute window worked. One-minute samples failed, as did a one-second and a one-millisecond sample. | Do not infer a minimum duration. Even two different one-hour windows gave different success outcomes. |
| Fractional seconds | Two day windows returned both endpoints 456 and 876 microseconds earlier respectively. Millisecond-aligned endpoints matched. | Preserve the returned period. The samples are consistent with millisecond truncation. |
| Historical windows | Thirty days and 366 days ending recently worked. Separate older week samples failed. | A long aggregate does not prove that the entire historical interval is retained. |
| Adjacent windows | Combined and left windows worked. The right window failed in each session. | A feed timestamp is not proof of a visit instant. Start and end inclusion remain unknown. |
| Empty periods | No successful zero-count report was observed. | Only an explicit count of zero establishes zero. Missing fields and errors must stay distinct. |

The HA service accepts up to microsecond precision. Additional trailing
zeroes are harmless. It rejects finer nonzero digits before Python can
silently change a boundary, as well as timestamps that overflow on UTC
conversion. The local 366-day cap uses elapsed UTC time. Equality, reversed
periods and overlong requests are rejected before network access. Tests
cover both seasonal clock changes, a one-microsecond interval, the exact cap,
empty summaries, missing counts, and preserving vendor-adjusted endpoints.

The feeder report has no pagination cursor. A projected list can be truncated
locally. Inspect the completeness fields before drawing conclusions. Recovery
must never substitute a wider report or silently return an older cached period.

#### Caller contract

A feeder report’s date range must supply both timezone-aware ISO datetimes, with
end later than start and at most 366 days apart. That local limit does not promise
historical retention. The weekly/yearly API does not accept a week/year argument.
Always use the period returned by the vendor.

Omitting the range asks the vendor to select a period; it does not request a
guaranteed rolling or lifetime report. A server error for one feeder or period
does not establish zero visits, an offline feeder, or a retention cutoff. The
service raises a safe error instead of returning another period or fabricated
counts. Failed reads are not cached, and successful reports for other periods
remain usable. Only authentication failures start reauthentication.

The client sends timezone-aware instants with microsecond precision.
It never rounds them to calendar days or widens a failing interval.
A short interval can fail even when a wider report for the same day succeeds.
Equivalent UTC-offset encodings refer to the same instants, but the vendor's
exact boundary inclusion and minimum supported duration are not established.
Echoed `reportPeriod` metadata alone does not verify timestamp-level filtering.
Empty-aggregate handling is a possible explanation for some server errors, not
a documented zero-visits result or a reason to suppress other failures.

`visitAggregateMetrics.busiestHourOfDay` is vendor summary-hour metadata. Although
the schema uses `DateTime`, its date can be outside the report's period. Preserve
the returned value; do not use it as a visit date, `last_seen`, physical freshness,
or evidence of a future visit. It is separate from both `reportPeriod` and
`fetched_at`. The date anchoring and timezone semantics are not guaranteed, and
the related species-summary `peakHour` field has not been independently verified.
`complete: true` means the selected fields are present, not that their temporal
meaning has been independently established.

The response includes `schema_version: 1`, `config_entry_id`, `account_id`,
`resource`, `status`, `data`, `complete`, `limit`, `pagination`, explicit paths for
truncated/missing/unknown fields, `fetched_at`, and `cache_ttl_seconds`. Known missing
or insufficient recaps return an unavailable status, not invented zero counts.
`complete` describes the selected projection; callers must still handle nullable
fields. Named-bird `STOPPED` state and missing statistics stay explicit. Individual
counts are distinct from species totals. Stable species IDs can remain useful
across language changes without implying recognition accuracy or exact taxonomy.

Smart Energy’s running profile is separate from the configured power profile.
`NOT_SUPPORTED` is distinct from disabled. Feature locks do not supply their cause;
subscription metadata does not prove an undocumented entitlement rule. Reported
video quality and camera field of view do not enable controls. Remote connections
are account metadata, never owned physical devices. Their expiry is recomputed
when cached data is returned, and unknown expiry remains unknown. Account features
can be requested with zero physical feeders if the vendor permits them.

`supportsLivestreamSnapshot` is an enum: `SUPPORTED`, `UNAVAILABLE`, or
`REQUIRES_FIRMWARE_UPDATE`. It is not a Boolean; testing whether its string is
nonempty would incorrectly treat every value as support. Unknown future values
are preserved without claiming support. These metadata reads do not start a
snapshot or camera session.

Cloud polling success does not prove fresh physical telemetry. Last Sync records
the successful account poll; a feeder's `presenceUpdatedAt` is a separate vendor
timestamp and is not guaranteed to track every metric or state change. The
incubating temperature and food sensors remain disabled by default; metadata
availability alone does not establish measurement accuracy.

One SDK adapter is created lazily per loaded account. Its bounded cache and
coalesced reads avoid duplicate requests. No force-refresh input bypasses the
TTLs. Unload cancels and awaits shared requests and clears cached account data.
If the client language changes during a read, `InsightLanguageError` prevents
mismatched data from being cached; retry after choosing a stable language. Public
service errors contain a safe error type rather than raw vendor response text.

The SDK bounds selected results, list lengths, cache bytes and concurrent reads;
exceeding a resource limit returns an error instead of silently cutting IDs or
URLs. Sample thumbnail addresses are temporary references, not archive URLs.
Billing details, account location/email, feeder coordinates/serials, invitation
or authentication tokens, and report-token material are not selected.

## Filter notifications by stable species ID

Use a species ID actually returned in your postcard details; do not infer an ID
from a translated name. For example, if Bird Buddy identifies a squirrel or another
visitor you want to exclude from notifications, copy its returned `species.id`.
Insert this action immediately after the `get_postcard_details` action in the
[notification example](../examples/notify_postcard.yaml), before its variables
and notification actions:

```yaml
- condition: template
  value_template: >-
    {% set ignored_ids = ['REPLACE_WITH_RETURNED_SPECIES_ID'] %}
    {{ postcard_details.species
       | selectattr('id', 'in', ignored_ids) | list | count == 0 }}
```

This skips a notification when any recognized species matches an ignored ID.
Unidentified visits still pass; add `postcard_details.species | count > 0` if you
also want to suppress them. Fetch complete details before filtering, because a
large event can omit its species list. Language changes alter display names, not
this ID comparison. The filter only controls this automation's notification; it
does not discard a postcard, change global ignored-species preferences or promise
that the vendor recognizes every squirrel or other visitor correctly.

The queries validate against the schema captured on 2026-12-24. Repository tests
use synthetic fixtures and mocked requests, including report failures and
capability enums. These offline checks do not establish account entitlement,
physical hardware behavior, report retention, or current availability. Standalone
API checks and live HA installation/lifecycle checks are separate validation
steps; account-specific evidence belongs in private release records.
