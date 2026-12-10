
"""Persistent application settings for YamaControl."""

from __future__ import annotations

import json
import os
import tempfile

from .theme import APP_DIR

SETTINGS_FILE = APP_DIR / "settings.json"

DEFAULT_SETTINGS = {
    "language": "en",
    "keyboard_layout": "latam_iso",
}


def load_settings() -> dict:
    """Load application settings, falling back to defaults."""
    settings = DEFAULT_SETTINGS.copy()

    try:
        if SETTINGS_FILE.exists():
            data = json.loads(
                SETTINGS_FILE.read_text(encoding="utf-8")
            )

            if isinstance(data, dict):
                settings.update(data)

    except (OSError, ValueError):
        pass

    return settings


def save_settings(settings: dict) -> None:
    """Save application settings to disk."""
    APP_DIR.mkdir(parents=True, exist_ok=True)

    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=SETTINGS_FILE.parent,
                                         delete=False) as stream:
            temporary = stream.name
            json.dump(settings, stream, indent=4, ensure_ascii=False)
        os.replace(temporary, SETTINGS_FILE)
    finally:
        if temporary is not None and os.path.exists(temporary):
            os.unlink(temporary)



def get_setting(key: str, default=None):
    """Retrieve an individual application setting."""
    return load_settings().get(key, default)


def set_setting(key: str, value) -> None:
    """Update an individual application setting."""
    settings = load_settings()
    settings[key] = value
    save_settings(settings)

def has_valid_settings() -> bool:
    """Check whether first-run configuration is complete."""

    from .i18n import SUPPORTED_LANGUAGES
    from .layout import SUPPORTED_LAYOUTS

    try:
        data = json.loads(
            SETTINGS_FILE.read_text(encoding="utf-8")
        )

        if not isinstance(data, dict):
            return False

        language = data.get("language")
        keyboard_layout = data.get("keyboard_layout")

        return (
            isinstance(language, str)
            and language in SUPPORTED_LANGUAGES
            and isinstance(keyboard_layout, str)
            and keyboard_layout in SUPPORTED_LAYOUTS
        )

    except (OSError, ValueError):
        return False