# YamaControl v1.0.0

![YamaControl]([https://github.com/JSekellick/redragon-yama-control/blob/feature/internationalization/assets/logo.png)

**English** | [Español](README.es.md)

A free, open-source Windows utility for configuring RGB lighting and macros on the **Redragon K550RGB-1 (Yama)** keyboard without relying on the official Redragon software.

## About this fork

This project is a community-maintained fork of [aldoboomer/redragon-yama-control](https://github.com/aldoboomer/redragon-yama-control). Full credit goes to the original developer, **aldoboomer**, for reverse-engineering the keyboard protocol, creating the original application, and enabling software-based programming of the dedicated G1–G12 macro keys.

This fork, maintained by [JSekellick](https://github.com/JSekellick), builds on that work to provide both English and Spanish interfaces, additional keyboard layouts, and a portable Windows application. The original Spanish interface and Latin American keyboard layout will be preserved.

The original copyright and [MIT license](LICENSE) are retained. This is an independent, unofficial project and is not affiliated with, endorsed by, or supported by Redragon. Changes in this fork are not necessarily endorsed by the upstream developer.

## Version 1.0.0

This version introduces a bilingual interface, independent ANSI/ISO layout selection, a standalone portable Windows build, first-run configuration and additional data protection. All 44 automated regression tests passed on the maintainer's Windows development system. The portable build has been tested on that system; independent clean-machine testing is still pending.

| Feature | Support |
|---|---|
| English and Spanish interface | Available; live selection |
| Latin American ISO and US ANSI visualization | Available; ANSI mapping partially verified on hardware |
| Independent language and keyboard layout | Saved between sessions |
| Dedicated G1–G12 macros | Available |
| Portable Windows x64 executable | Available in release package |

The original application displays a Latin American Spanish ISO keyboard, including **Ñ**, the **`< >`** key beside left Shift, and the **`}`** key beside Enter. The original developer reports that the official software displays only the US ANSI layout and cannot individually illuminate those additional keys.

![Original lighting tab in Spanish](https://raw.githubusercontent.com/JSekellick/redragon-yama-control/main/docs/iluminacion.png)

*Screenshots show the original Spanish interface; current interface differs; updated screenshots are planned.*

## What it fixes

The following fixes were introduced by the original project.

| Problem with official software | Cause identified upstream | Solution |
|---|---|---|
| Red and green are reversed | The keyboard expects green-red-blue order, while the software sends red-green-blue | Colors appear as selected |
| Only the US English keyboard is displayed | The image and configuration use an ANSI keyboard | Latin American ISO keys, including Ñ, `< >`, and `}`, can be displayed and illuminated |
| G1–G12 cannot be assigned macros through software | G keys are disabled in the official configuration | Assign any macro to any G key, independently for profiles P1, P2 and P3 |

Additional features include:

- Generate macros from text using the active Windows keyboard layout, including ñ, accented characters and @ with AltGr where applicable.
- Edit individual keystrokes within long macros.
- Paint lighting by groups, rectangles and gradients.
- Save lighting designs, with undo and redo.
- Preview animated effects on screen.
- Back up the keyboard's entire configuration memory.

## Quick start — portable Windows x64

1. Open the [GitHub Releases page](https://github.com/JSekellick/redragon-yama-control/releases) and select the available release or release candidate.
2. Download its portable ZIP, extract it to a writable folder, and close the official Redragon software completely.
3. Connect your supported keyboard and run `YamaControl.exe`.
4. On first launch, choose your interface language and physical keyboard layout. Keep the automatically created keyboard backup before making changes.

Python is not required for the bundled executable. The executable is unsigned, so Windows may display a reputation or publisher warning. Verify the source and the published SHA-256 checksum before running it; do not disable security protections. Move the entire extracted folder, including `Data`, to retain settings and backups. Do not share that personal data folder.

## Requirements for running from source

- **Windows 10 or 11.**
- **Python 3.10 or later.** Download from [python.org](https://www.python.org/downloads/) and select **Add python.exe to PATH** during installation. This fork is being developed using Python 3.12; compatibility of new changes with every supported Python version has not yet been verified.
- A **Redragon K550RGB-1 (Yama)** connected via USB. Windows identifies it as `RGB Keyboard`, with USB ID `320F:5000`.

## Installation and launch

1. Download the project using either method:
   - **Without Git:** select the desired branch on [GitHub](https://github.com/JSekellick/redragon-yama-control), then choose **Code → Download ZIP** and extract it to a folder of your choice.
   - **With Git:**

     ```powershell
     git clone https://github.com/JSekellick/redragon-yama-control.git
     cd redragon-yama-control
     ```

     2. **Close the official Redragon software**, including its notification-area icon. Both applications communicate with the keyboard and can interfere with one another. If you no longer use the official software, you may uninstall it.
3. Open the project folder and double-click `Yama.bat`.
   - On first launch, a console window appears while the required `hidapi` library is installed into a local `.venv` virtual environment.
   - Subsequent launches open the application directly.

Alternatively, from PowerShell in the project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m yama
```

Keyboard lighting and saved macros are stored **on the keyboard itself**. The application does not need to remain open or start with Windows. No firmware replacement is required. Application preferences and saved local files are separate from onboard settings.

## Usage

Select the **profile (P1, P2 or P3)** you want to edit at the top of the application. Lighting and G-key assignments are configured per profile. Use the physical P1–P3 keys to change profiles on the keyboard.

Use the language selector to switch between English and Español and the layout selector to match your physical keyboard. Both preferences are saved between sessions. The Windows input layout is independent of these selections.

### Lighting

The lighting controls below are described in English, with original Spanish labels where useful.

- **Effect (Efecto):** static, breathing, waves, rainbow, keypress-reactive effects, stars and more. Each effect enables only the controls it uses: speed, direction, color or multicolor.
- **Custom (Personalizado):** assign one color per key.
  - Click or drag with the brush (*Pincel*), or paint an entire area using the rectangle tool (*Rectángulo*).
  - Group buttons paint WASD, arrows, letters, numbers, F1–F12, numpad, navigation or special keys.
  - Apply a horizontal or vertical gradient from the brush color to a second color.
  - Enter hexadecimal colors, select recent colors, or right-click a key to sample its color.
  - Undo/Redo: Ctrl+Z / Ctrl+Y.
- **Designs (Diseños):** save named designs and reload them later. Copy profile transfers lighting to another profile.
- **Animated preview:** displays an approximate animation of the effect on screen.
- Lighting changes are not sent to the keyboard until you select **Apply to Keyboard (Aplicar al teclado)**.

Custom per-key lighting is static in the current implementation. Built-in effects animate independently; custom animated gradients are not currently supported. Direction is available for Short Wave, Long Wave, Color Wheel and Vertical Rainbow only.

### G1–G12 macros

![Original macro tab in Spanish](https://raw.githubusercontent.com/JSekellick/redragon-yama-control/main/docs/macros.png)

1. Select **New (Nueva)** to create a macro and give it a name.
2. Use **â— Record (Grabar)** to capture keystrokes, then **â–  Stop (Detener)**, or select **Enter Textâ€¦ (Escribir textoâ€¦)** to generate events from text.
3. Double-click an incorrect key to replace it. **Delete Key (Borrar tecla)** removes a complete keypress. Recorded or generated events are inserted after the selected event, or at the end if none is selected.
4. In the right-hand panel, select the G key that should execute the macro and click **Save Macros to Keyboard (Guardar macros en el teclado)**.

- **Factory Default (De fábrica)** restores the G key's original behavior: playing a macro recorded directly on the keyboard using its Rec key.
- The keyboard provides **3,072 bytes** of shared macro storage, approximately 350 simple keystrokes. Actual capacity depends on event count and names. The editor displays current memory usage.

### Backup

On first successful startup with the keyboard connected, the application attempts to back up its existing configuration if an initial backup does not exist. Portable builds store it at `Data/respaldo-inicial.json` beside the executable. Source builds use:

```text
%APPDATA%\yama-control\respaldo-inicial.json
```

Use the **Backup (Respaldo)** tab to create additional backups or restore a saved configuration. Restoring replaces the keyboard's stored configuration. Keep an original backup in a safe location before making changes.

## Keyboard compatibility

- **Latin American Spanish (ISO):** the original supported visualization and LED mapping.
- **Spanish (Spain, ISO):** according to the upstream project, the physical key positions are compatible, although some on-screen labels differ, such as Ç.
- **US English (ANSI):** the upstream project reports lighting and macro support; dedicated macro programming and onboard persistence have been manually verified on the maintainer's US keyboard. Native ANSI visualization is available. Twenty-two LED positions were checked, including two unused positions; the remaining positions are inferred from the original mapping and have not been individually verified.
- **Text-generated macros:** use the active Windows keyboard layout. Ensure the intended Windows layout is active when generating and playing punctuation-sensitive macros.

To request another layout, open a GitHub issue. Physical key positions are defined in [`yama/layout.py`](yama/layout.py).

## Troubleshooting

**The volume wheel does nothing.** The wheel is independent of this utility. The keyboard sends standard volume-up and volume-down commands. Another application may be intercepting them:

- **Voicemeeter:** under *Menu → Shortcut Key (Hook)*, disable **Hook Volume Keys**. When enabled, the wheel adjusts Voicemeeter rather than Windows volume.
- **Discord** or other applications with global shortcuts: try closing them.

Close the suspected programs and turn the wheel again. Windows should display its volume indicator.

**Keyboard not found (No encontré el Redragon Yama).** Check the USB connection and make sure the official Redragon software is fully closed, including in the notification area.

## Warnings and disclaimer

- The original project was tested only with the Redragon K550RGB-1 (Yama). Other keyboards may share USB ID `320F:5000` but have different internal mappings. A matching USB ID alone does not guarantee compatibility. Using the utility on another model may assign keys incorrectly or overwrite configuration data. Avoid unsupported hardware unless you understand the risks.
- Back up your keyboard before making changes. This utility writes directly to onboard configuration memory; restoring a backup also replaces stored data.
- The original developer notes that the nonvolatile lighting memory has a finite write endurance, typically thousands of writes, and considers ordinary use acceptable. Exact endurance is not independently established for every device. Avoid unnecessary repeated writes; the application does not stream animated per-key colors from the PC for this reason.
- Macros and backups may contain readable passwords, PINs or other sensitive text. Do not commit personal backups, macro exports or credentials to GitHub. Do not use macros as a secure password storage mechanism.
- This software is provided **as is**, without warranty, under the [MIT license](LICENSE). Use it at your own risk. Neither the upstream author nor the fork maintainer guarantees compatibility, uninterrupted operation or recovery from incorrect configuration writes. Refer to the license for the applicable warranty and liability terms.
- This project is unofficial and independent of Redragon. Product names are used solely to identify compatible hardware.

## How it works (protocol)

The original developer reverse-engineered the official executable (`Redragon K550RGB-1 Keyboard.exe`, 2022) and verified the protocol on the keyboard. See [`yama/device.py`](yama/device.py) and [`yama/macros.py`](yama/macros.py) for details.

- USB `320F:5000`, vendor HID collection `0xFF1C/0x92`, 64-byte packets with report ID `0x04` and a 16-bit checksum in bytes 1–2.
- Commands: `01` start, `02` end, `03` capabilities, `05/06` read/write lighting (`0x2A`-byte blocks per profile), `07/08` keymap (`0x200` bytes per profile), `09/0A` macros, `10/11` per-key colors (`0x200` bytes per profile, in **G, R, B** order).
- Macro capacity: byte 11 of capabilities × 128; 3,072 bytes on the Yama.
- A G key assigned to a macro is stored as `05 01 <index>`. The factory entry is `06 cc cc`, where `cc = 0x11 + n`.
- Macro events require a delay of at least 10 ms. At 0 ms, the keyboard skips the event.

The original project identifies this chip family as the one [OpenRGB](https://openrgb.org) calls EVision. Its effect parameter table informed the original implementation.

## Development and contributions

Run the automated tests from the repository root:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

All 44 automated regression tests passed on the Windows development system. Build a portable package with `powershell -ExecutionPolicy Bypass -File .\build.ps1` after installing PyInstaller in the project virtual environment. The build creates a ZIP and SHA-256 checksum in `release/`.

See [DEVELOPMENT.md](DEVELOPMENT.md) for architecture and development notes, [ROADMAP.md](ROADMAP.md) for planned improvements, and [CHANGELOG.md](CHANGELOG.md) for project changes, in the repository.

Contributions, bug reports and additional translations are welcome. Keep UI language separate from hardware identifiers and keyboard geometry, preserve the original protocol and license, and test changes before submitting a pull request. Never attach personal macro contents or unredacted keyboard backups to issues.

## Credits and license

- **Original author:** [aldoboomer](https://github.com/aldoboomer) — original application, protocol research and hardware support.
- **Upstream repository:** [aldoboomer/redragon-yama-control](https://github.com/aldoboomer/redragon-yama-control).
- **Fork maintainer:** [JSekellick](https://github.com/JSekellick) — bilingual interface development and US ANSI and portable application improvements.
- **OpenRGB:** credited by the original project for EVision effect parameter information.

Distributed under the original [MIT license](LICENSE). The original copyright notice must be preserved in redistributed copies.
