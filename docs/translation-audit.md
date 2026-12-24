# Translation audit for 0.2.0

The four shipped locales each cover all 49 entries in `strings.json`.
Home Assistant loaded all 196 localized values on 2025.1.4, 2026.7.1 and
2026.12.3. The check includes setup, reauthentication, polling options,
entity states, the device trigger and all three Repairs messages.

| Locale | Corrections and review focus |
| --- | --- |
| English (en) | Factory reset is a state. The retired report-token event belongs to the integration. |
| German (de) | Consistent sign-in terminology. Readiness no longer implies a visitor. Distinguish a removed camera from a pending removal. |
| Dutch (nl) | Pending removal and reset no longer imply that work has started. Readiness no longer implies recording. Check the preferred term for the feeder. |
| Swedish (sv) | Consistent metric levels and postcard terminology. Check the in-app power mode labels and the wording for pending reset. |

## Checks before publication

In every locale, sign-in through another provider is distinct from email
and password sign-in. The intake warning separates retrying an event from
checking an uncertain action in the Bird Buddy app. Ask a fluent reviewer
to confirm that distinction and the migration wording in the actual UI.
No native-speaker approval is recorded here.

Do not translate the event and action field identifiers or the literal
`selection_policy: server`. The tests render `{error_type}` and
`{removal_version}`, check the alias names and versions and compare the
polling range and default with the integration constants. They also check
the state keys against the installed client's enums.

This audit covers the shipped HA translation catalogs. Action descriptions
in `services.yaml`, blueprint instructions and hard-coded entity labels
outside those catalogs still use English. Translation coverage does not
measure native fluency or guarantee a fully localized interface.

Run the focused checks in each prepared [test environment](../DEVELOPMENT.md).

```sh
.venv/bin/python -m pytest --no-cov tests/test_translation_contracts.py tests/test_documentation_examples.py -k 'translations or translation_contracts'
```
