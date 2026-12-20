# Working on the Bird Buddy integration

Read [ROADMAP.md](ROADMAP.md) on main before switching to a draft branch.
The integration lives in `custom_components/birdbuddy`. Its client is
[JoeQuantum/pybirdbuddy](https://github.com/JoeQuantum/pybirdbuddy).

## Development

- For the 0.1.11 baseline use an isolated Python 3.12 environment. From this
  root run `python -m pip install -r requirements.test.txt` and
  `python -m pytest`. Keep the SDK checkout off this environment's import path.
- For the candidates, follow DEVELOPMENT.md and tests/ha_targets.json.
  Run `make deps PYTHON=python3.14` and `make check`, then verify the
  minimum, modern and current HA lanes and import smoke test before release.
  The November matrix covered 2025.1.4, 2026.7.1 and 2026.11.1.
- Keep manifest.json and requirements.txt aligned. Check the installed
  client's direct_url.json against the immutable pin. A sibling editable
  checkout can help diagnose a problem but cannot establish release compatibility.

## Preserve behavior and privacy

- Keep the birdbuddy domain, config entries, device and entity identities,
  disabled states, polling options, Last Sync, visitor history and five-image
  carousel stable. Adapt upstream fixes selectively.
- Persist intake before advancing checkpoints. Test interruption and replay,
  stale membership, pending media and ambiguous actions. Keep event payloads
  within recorder limits and expose complete detail separately.
- Use mocks and synthetic fixtures. Treat live account access, deployment,
  collection, identification, sharing, firmware, controls and camera sessions
  as separate operations requiring explicit authorization. Keep HA storage,
  backups, credentials, signed URLs and private recordings out of Git.
