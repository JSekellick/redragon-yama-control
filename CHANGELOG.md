# Changelog

All notable changes to YamaControl are documented here.

## [Unreleased]

## [1.0.0] — prepared for release

### Added
- English and Spanish interface, live translation, persistent independent keyboard layout selection and bilingual first-run setup.
- Native US ANSI visualization and per-key RGB editing alongside upstream Latin American ISO support.
- Portable Windows x64 executable, local Data directory, original branding, icon and Windows version metadata.
- Automated PowerShell build, portable ZIP packaging and SHA-256 checksum.
- Regression tests for internationalization, macro editing stability, backup validation, USB errors, corrupted data and design persistence.

### Changed
- Macro assignments use indices rather than localized strings.
- Defensive macro selection and recording handling, including release events for held keys when stopping.
- Backup validation before restoration, incomplete USB response detection and corrupted macro validation.
- Atomic settings and lighting design saves; malformed design protection and preservation of original USB session errors.

### Verified
- 44 automated tests passed on the Windows development system.
- G1–G12 programming, 3072-byte macro storage and onboard persistence on the maintainer's keyboard.
- Portable executable launch, first-run setup and transfer of settings with the Data folder.
- 22 ANSI LED positions checked (two unused); remaining positions inferred.

### Preserved
- Upstream USB protocol, original ISO layout, macro format and backup format.
- Original copyright, MIT license and upstream attribution.

### Known limitations
- Standard-key remapping and custom RGB animations are not implemented.
- Windows executable is unsigned; clean-machine and removable-storage testing pending.
- Linux and macOS support are not established.
