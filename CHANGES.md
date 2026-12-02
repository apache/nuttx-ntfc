# Change Log

## Unreleased

- Add a device reached through any console command (``command`` device).
- Let ``ntfc.extensions`` plugins add device types (``devices`` entry).

## 0.0.4

- Add Renode device support.
- Fail the build when a Kconfig override is not applied.
- Report a slow command as TIMEOUT instead of a flood.
- Fix slow match_all lookups on large console output.
- Add exclude_test to session.json to skip tests per board.
- Refuse commands longer than the target CONFIG_LINE_MAX.
- Reopen serial ports that disappear on target reset (USB re-enumeration).
- Do not treat a target idle at its prompt as a busy loop.
- Add the console over a NuttX netdev console (UDP or CAN ISO-TP) for sim, QEMU
  and real hardware (``netdev`` device).
- Detect the "_" C symbol prefix of RH850 and RX images.

## 0.0.3

- Add GDB and coredump debugging tools.
- Support kernel-mode NuttX builds and application images.
- Add Linux target support.
- Add line-buffered simulator and QEMU writes.
- Add manifest-driven multi-core flashing and flash-only mode.
- Support alternatives and wildcards in test requirements.

## 0.0.2

- Add serial, QEMU, SMP, and multi-core target support.
- Add automatic build, flash, and Kconfig overrides.
- Add parallel product, core, and session execution.
- Add test filtering, ordering, and timeout controls.
- Add reports, log monitoring, recovery, and test parsers.

## 0.0.1

- Initial public release.
