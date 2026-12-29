# Bird Buddy Plus changelog

## 0.4.0 · Release candidate

- Install the versioned `pybirdbuddy-plus==0.4.0` client from PyPI.
- Mask passwords during setup and reauthentication.
- Serve previews through Home Assistant and include local icons and logos.
- Remove direct media links from visitor attributes and live, legacy and
  backfill events. See the [automation changes](docs/automation-migration.md#moving-to-040)
  before upgrading. The detail action still returns temporary links.

[Release notes](docs/release-notes-0.4.0.md)

## Earlier releases

- [0.3.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.3.0)
  added optional account insights and postcard moments.
- [0.2.0](https://github.com/JoeQuantum/ha-birdbuddy/releases/tag/v0.2.0)
  introduced durable postcard intake and modern collection actions.
