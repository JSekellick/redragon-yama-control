
"""Persistent application settings for YamaControl."""

from __future__ import annotations

import json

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

    SETTINGS_FILE.write_text(
        json.dumps(settings, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


def get_setting(key: str, default=None):
    """Retrieve an individual application setting."""
    return load_settings().get(key, default)


def set_setting(key: str, value) -> None:
    """Update an individual application setting."""
    settings = load_settings()
    settings[key] = value
    save_settings(settings)
