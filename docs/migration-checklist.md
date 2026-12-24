# Household migration checklist

**Release gate open.** Synthetic fixtures cover the failure modes below.
A disposable session with live Bird Buddy reads covers cloud compatibility.
Neither establishes compatibility with a particular household.

## Before opening the lab

- [ ] Obtain an authorized, pseudonymized 0.1.11 export and its HA version.
      Keep raw backups, credentials, recovery keys, signed media, locations
      and notification targets private. Keep aliases consistent across entries,
      devices, entities, dashboards, history, automations and scripts.
- [ ] Work in a disposable environment without access to production. Block
      external traffic before HA starts. Load only reviewed fixture integrations.
      Inspect household templates and scripts as data. Capture actions locally.
- [ ] Restore a consistent copy including recorder, registry and hidden storage.
      Verify a second restore before changing versions. Record the installation
      channel, user names, disabled states, interval, visitor history, five image
      slots and Last Sync. Keep HA platform upgrades separate.

## At each upgrade

- [ ] Move from 0.1.11 to the complete 0.2.0 package and its pinned client.
      Check the installed Git revision. Stop on dependency mismatch. Keep
      the entry intact through setup, reload and restart.
- [ ] Verify account binding, IDs, custom names, disabled controls, recorder
      integrity, dashboard references and history after each change. Check
      Lovelace content even if HA moves the dashboard between storage files.
- [ ] Inventory legacy listeners, downloaded blueprints, scripts and templates.
      Follow the [automation migration examples](automation-migration.md).
      Simulate an interrupted delivery. Check tags and stable event IDs.
      Keep external calls disabled.
- [ ] Snapshot the verified core state before adding 0.3.0. Check all eight
      resources on demand. Assert no automatic insights reads, cross-account
      data or duplicate events. Compare intake receipts and pending work.
- [ ] Stop HA during an update in the disposable copy. Rehearse an incomplete
      file copy and unavailable client. Restore the entire verified pair and
      check the next two starts. Do not recreate entries to clear a setup error.

## Recovery decision

- [ ] Roll insights back to the paired core build with insight consumers disabled.
      Keep stock 0.1.11 offline. Even a feed listener can trigger a sighting
      conversion. The separate recovery patch has only offline evidence.
- [ ] Use the [rollback procedure](diagnostics-and-restore.md#rollback-checklist).
      Verify that pending work replays once and successful or uncertain actions
      remain protected. Preserve newer receipts across old snapshot restores.
      A rollback cannot undo a cloud effect.
- [ ] Record discrepancies and the separately reviewed release decision.
      Keep writes, firmware, streaming and external automations disabled.
