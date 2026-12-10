
# YamaControl Development Guide

## Project Objectives

Extend the original Redragon Yama Control application
with multilingual support, additional keyboard layouts,
improved usability, and portable Windows distribution.

## Development Environment

- Windows
- Python 3.12
- Visual Studio Code
- Pylance
- Git
- HIDAPI
- Tkinter

## Running the Application

    python -m yama

## Running Automated Tests

    python -m unittest discover -s tests -v

## Application Architecture

| Module | Responsibility |
|---|---|
| app.py | Main graphical interface and macro editor |
| device.py | USB communication |
| macros.py | Macro encoding, decoding and key mappings |
| layout.py | Physical keyboard and LED mappings |
| lighting.py | RGB lighting interface |
| effects.py | Lighting effects |
| theme.py | Shared interface colors and storage path |
| i18n.py | Internationalization |
| settings.py | Persistent application preferences |

## Design Principles

- Preserve original developer attribution.
- Preserve the original MIT license.
- Keep application language independent of keyboard layout.
- Keep hardware identifiers independent of displayed text.
- Avoid unnecessary changes to the USB protocol.
- Preserve existing keyboard configurations.
- Test each development milestone.
- Never commit personal macros or keyboard backups.
- Prioritize portable operation.

## Hardware Verification

- Keyboard: Redragon Yama K550
- Manufacturer reported by USB: Evision
- USB Vendor ID: 0x320F
- USB Product ID: 0x5000
- Device release: 0x0103
- Macro storage: 3072 bytes
- Profiles: 3
- Dedicated macro keys: 12

## Known Technical Debt

- Existing Pylance type-checking diagnostics.
- Some untranslated dialogs and status messages.
- Latin American-specific keyboard visualization.
- Language switching during active recording requires
  additional testing.
- Portable storage not yet implemented.
- Internationalization regression tests needed.
