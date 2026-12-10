
"""Internationalization support for YamaControl."""

from __future__ import annotations

SUPPORTED_LANGUAGES = {
    "en": "English",
    "es": "Español",
}

DEFAULT_LANGUAGE = "en"

_language = DEFAULT_LANGUAGE

TRANSLATIONS = {
    "en": {
        "app.title": "Redragon Yama — Control",
        "app.profile": "Profile:",
        "app.read_keyboard": "Read from keyboard",
        "tab.lighting": "Lighting",
        "tab.macros": "Macros G1–G12",
        "tab.backup": "Backup",
        "tab.settings": "Settings",
        "settings.language": "Application language",
        "settings.layout": "Keyboard layout",
        "settings.portable": "Portable mode",
        "app.language": "Language:",
    },
    "es": {
        "app.title": "Redragon Yama — control",
        "app.profile": "Perfil:",
        "app.read_keyboard": "Leer del teclado",
        "tab.lighting": "Iluminación",
        "tab.macros": "Macros G1–G12",
        "tab.backup": "Respaldo",
        "tab.settings": "Configuración",
        "settings.language": "Idioma de la aplicación",
        "settings.layout": "Distribución del teclado",
        "settings.portable": "Modo portátil",
        "app.language": "Idioma:",
    },
}


def set_language(language: str) -> None:
    """Set the active application language."""
    global _language

    if language not in SUPPORTED_LANGUAGES:
        raise ValueError(f"Unsupported language: {language}")

    _language = language


def get_language() -> str:
    """Return the active application language."""
    return _language


def tr(key: str, **kwargs) -> str:
    """Return translated text with fallback support."""
    text = TRANSLATIONS[_language].get(
        key,
        TRANSLATIONS[DEFAULT_LANGUAGE].get(key, key),
    )

    return text.format(**kwargs) if kwargs else text
