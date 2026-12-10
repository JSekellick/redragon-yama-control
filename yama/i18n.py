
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
                # Macro editor
        "macro.saved": "Saved Macros",
        "macro.new": "New",
        "macro.delete": "Delete",
        "macro.name": "Name",
        "macro.repeat": "Repeat",
        "macro.action": "Action",
        "macro.key": "Key",
        "macro.delay": "Delay (ms)",
        "macro.record": "● Record",
        "macro.stop": "■ Stop",
        "macro.enter_text": "Enter Text…",
        "macro.change_key": "Change Key",
        "macro.change_delay": "Change Delay",
        "macro.delete_key": "Delete Key",
        "macro.clear": "Clear",
        "macro.real_timing": "Record actual timing",
        "macro.factory": "Factory Default",
        "macro.save": "Save Macros to Keyboard",
        "macro.press": "Press",
        "macro.release": "Release",
        "macro.g_keys": "G Keys",
        "macro.profile_keys": "G Keys for Profile P{profile}",
        "macro.memory": "Macro memory: {used} of {limit} bytes ({percent}%)",
        "macro.edit_hint": (
            "Double-click Key or Delay to edit. Record and Enter Text "
            "insert after the selected event (at the end if none is selected)."
        ),
        "macro.assignment_hint": (
            "Factory Default preserves the G key's original behavior: "
            "it plays macros recorded using the keyboard's Rec key. "
            "Assignments are profile-specific (P1, P2, P3)."
        ),
        "macro.record_end": "at the end",
        "macro.record_after": "after event {event}",
        "macro.record_hint": (
            "Recording ({where}): press the keys "
            "(the Windows key opens the Start menu)."
        ),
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
                # Macro editor
        "macro.saved": "Macros guardadas",
        "macro.new": "Nueva",
        "macro.delete": "Borrar",
        "macro.name": "Nombre",
        "macro.repeat": "Repetir",
        "macro.action": "Acción",
        "macro.key": "Tecla",
        "macro.delay": "Espera (ms)",
        "macro.record": "● Grabar",
        "macro.stop": "■ Detener",
        "macro.enter_text": "Escribir texto…",
        "macro.change_key": "Cambiar tecla",
        "macro.change_delay": "Cambiar espera",
        "macro.delete_key": "Borrar tecla",
        "macro.clear": "Vaciar",
        "macro.real_timing": "Grabar tiempos reales",
        "macro.factory": "De fábrica",
        "macro.save": "Guardar macros en el teclado",
        "macro.press": "Presiona",
        "macro.release": "Suelta",
        "macro.g_keys": "Teclas G",
        "macro.profile_keys": "Teclas G del perfil P{profile}",
        "macro.memory": "Memoria de macros: {used} de {limit} bytes ({percent}%)",
        "macro.edit_hint": (
            "Doble clic en Tecla o Espera para corregir. Grabar y "
            "Escribir texto insertan después del evento seleccionado "
            "(sin selección, al final)."
        ),
        "macro.assignment_hint": (
            "«De fábrica» deja la G como viene: reproduce lo que "
            "grabes con la tecla Rec del teclado. Las asignaciones "
            "son por perfil (P1, P2, P3)."
        ),
        "macro.record_end": "al final",
        "macro.record_after": "después del evento {event}",
        "macro.record_hint": (
            "Grabando ({where}): presiona las teclas "
            "(la tecla Windows abre el menú Inicio)."
        ),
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
