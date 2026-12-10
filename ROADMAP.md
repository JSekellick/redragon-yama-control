# YamaControl Development Roadmap

## Phase 1: Development Environment
- [x] Python, virtual environment, Git and VS Code
- [x] Fork, preserve history and development branch
- [x] Hardware verification and baseline automated tests

## Phase 2: Internationalization
- [x] English/Spanish engine, live selection and persistent preferences
- [x] Main window, macro controls, key names, dialogs and recording controls
- [x] Lighting effects, backup interface and device errors
- [x] Internationalization regression tests

## Phase 3: Keyboard Layouts
- [x] Preserve Latin American ISO layout
- [x] US ANSI visualization and independent persistent selector
- [x] Layout-aware macro labels and punctuation mapping
- [x] Check 22 ANSI LED positions on hardware (two unused)
- [ ] Independently verify remaining inferred LED positions

## Phase 4: Application Enhancements
- [x] Resolve reported Pylance diagnostics
- [x] Improve error handling and data protection
- [x] Expand automated tests to 44 passing tests
- [ ] Shortcut presets and individual macro import/export (post-release)
- [ ] Improve visualization and interface (post-release)

## Phase 5: Portability
- [x] Portable storage, settings and backups
- [x] Standalone Windows x64 executable and application icon
- [x] Bilingual first-run setup
- [x] Version metadata, build script, ZIP and checksum
- [ ] Integrate custom icon into application window
- [ ] Test on Windows without Python installed
- [ ] Test from removable storage

## Phase 6: Public Release
- [x] English and Spanish README drafts and developer documentation
- [x] 44 automated regression tests passed
- [x] Local portable ZIP built
- [ ] Review final documentation and contributor guidance
- [ ] Updated screenshots
- [ ] Verify final clean package and third-party license notices
- [ ] Merge development branch and publish release candidate
- [ ] Final hardware and clean Windows testing
- [ ] Publish v1.0.0
- [ ] Offer pull request to original developer

## Phase 7: Next-Generation User Interface (Post-Release)

- [ ] Evaluate modern graphical interface frameworks
- [ ] Establish application design system
- [x] Create custom application branding and icons (initial branding)
- [ ] Modern navigation sidebar
- [ ] Light and dark themes
- [ ] Custom accent colors
- [ ] Realistic interactive keyboard visualization
- [ ] RGB glow effects and improved animated previews
- [ ] Visual G1–G12 macro assignment interface
- [ ] Drag-and-drop macro editor
- [ ] Visual macro timeline
- [ ] Lighting preset gallery
- [ ] Device connection dashboard
- [ ] Responsive and resizable interface
- [ ] Accessibility improvements
- [ ] Preserve bilingual and multi-layout support
- [ ] Release next-generation YamaControl

## Phase 8: Cross-Platform Support

- [ ] Abstract operating system-specific functionality
- [ ] Implement Linux keyboard event mapping
- [ ] Implement Linux text-to-macro conversion
- [ ] Create USB udev permission rules
- [ ] Implement platform-specific storage directories
- [ ] Support X11 and Wayland
- [ ] Test on Ubuntu
- [ ] Test on Fedora
- [ ] Test on Debian
- [ ] Create portable Linux distribution
- [ ] Evaluate AppImage packaging
- [ ] Establish cross-platform automated testing
- [ ] Investigate macOS compatibility

## Phase 9: Advanced Keyboard Customization

- [ ] Complete physical keyboard visualization
- [ ] Black and white keyboard appearance options
- [ ] Interactive G1–G12 macro buttons
- [ ] Map all physical keyboard key indices
- [ ] Full keyboard key remapping
- [ ] Assign macros to standard keys
- [ ] Investigate multimedia key customization
- [ ] Investigate shortcut button customization
- [ ] Investigate volume roller customization
- [ ] Restore individual keys to factory defaults
- [ ] Restore entire keymap to factory defaults
- [ ] Prevent accidental removal of essential key assignments

- [ ] Disable supported individual keys
- [ ] Visual key assignment editor with customized key highlights and macro names
- [ ] Per-profile key assignments and keymap import/export
- [ ] Achieve official software feature parity

## Phase 10: Advanced RGB Animation Engine

- [ ] Investigate volatile RGB streaming and supported hardware commands
- [ ] Establish safe write behavior and performance limits
- [ ] Explore custom flowing gradients, zones, layered effects and audio-reactive lighting
- [ ] Visual animation editor and preset import/export
- [ ] Optional background engine if supported without unsafe persistent writes
