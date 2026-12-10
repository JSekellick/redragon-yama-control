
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
        "lighting.invalid_designs": "Lighting design file is invalid or unreadable. The original file has not been changed.",
        "device.invalid_macros": "Invalid or incomplete macro data.",
        "device.short_response": "Incomplete keyboard response to command 0x{cmd:02X}.",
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
        # Dialogs and status messages
        "dialog.settings": "Settings",
        "dialog.error": "Error",
        "dialog.keyboard_not_found": "Keyboard Not Found",
        "dialog.save_settings_error": "Unable to save language preference.",
        "dialog.delete_macro": "Delete Macro",
        "dialog.delete_macro_confirm": "Delete «{name}»?",
        "dialog.delay": "Delay",
        "dialog.change_key": "Change Key",
        "dialog.select_one_event": "Select a single event.",
        "dialog.press_new_key": "Press the new key…",
        "dialog.enter_text": "Enter Text",
        "dialog.enter_text_prompt": (
            "Text that the macro should type "
            "(use \\n for Enter):"
        ),
        "dialog.skipped_characters": "Skipped Characters",
        "dialog.skipped_characters_message": "Unable to type: {characters}",
        "dialog.empty_macros": "Empty Macros",
        "dialog.empty_macros_message": (
            "These macros contain no events: {names}"
        ),
        "dialog.insufficient_space": "Insufficient Space",

        # Status messages
        "status.keyboard_read": (
            "Read from keyboard. Active profile: P{profile}."
        ),
        "status.macros_saved": (
            "Macros saved to keyboard ({usage})."
        ),

        # Backup
        "backup.file_type": "Backup",
        "backup.restore": "Restore",
        "backup.restore_confirm": (
            "This will replace everything stored on the keyboard. Continue?"
        ),
        "backup.saved": "Backup saved to {path}",
        "backup.restored": "Backup restored.",
        # Additional macro dialogs
        "dialog.delay_prompt": (
            "Milliseconds to wait after the event:"
        ),
        "dialog.delay_prompt_multiple": (
            "Milliseconds to wait after the event "
            "(applies to all selected events):"
        ),
        "dialog.memory_without_names": (
            "The macros use {used} of {limit} bytes. "
            "Without saving their names, they use {short} bytes "
            "and will fit (when read again, they will be named "
            "Macro 1, Macro 2…). Save without names?"
        ),
        "dialog.memory_exceeded": (
            "The macros use {used} bytes, but the keyboard "
            "supports {limit}. Shorten or delete a macro."
        ),
        "status.memory_used": "{used} of {limit} bytes used",

        # Backup interface
        "backup.description": (
            "A backup saves everything stored in the keyboard's "
            "memory: lighting effects and colors for all three "
            "profiles, macros, and key assignments.\n\n"
            "The first time you opened this application, "
            "an automatic backup was saved to:\n{path}"
        ),
        "backup.save_button": "Save Backup…",
        "backup.restore_button": "Restore Backup…",
        "backup.save_title": "Save Keyboard Backup",
        "backup.open_title": "Restore Keyboard Backup",
        # Lighting interface
        "lighting.effect": "Effect",
        "lighting.brightness": "Brightness",
        "lighting.speed": "Speed",
        "lighting.direction": "Direction",
        "lighting.effect_color": "Effect Color",
        "lighting.multicolor": "Multicolor",
        "lighting.brush": "Brush",
        "lighting.recent": "Recent",
        "lighting.eyedrop": "(right-click a key to pick its color)",
        "lighting.rectangle": "Rectangle",
        "lighting.all": "All",
        "lighting.clear": "Turn All Off",
        "lighting.gradient": "Gradient from brush to",
        "lighting.horizontal": "↔ Horizontal",
        "lighting.vertical": "↕ Vertical",
        "lighting.redo": "Redo",
        "lighting.undo": "Undo",
        "lighting.designs": "Designs",
        "lighting.load": "Load",
        "lighting.save_as": "Save As…",
        "lighting.delete": "Delete",
        "lighting.copy_to": "Copy to",
        "lighting.copy_profile": "Copy Profile",
        "lighting.apply": "Apply to Keyboard",
        "lighting.animated": "Animated Preview",
        "lighting.group.wasd": "WASD",
        "lighting.group.arrows": "Arrows",
        "lighting.group.letters": "Letters",
        "lighting.group.numbers": "Numbers",
        "lighting.group.functions": "F1–F12",
        "lighting.group.numpad": "Numpad",
        "lighting.group.navigation": "Navigation",
        "lighting.group.special": "Special",
        "lighting.unused": "Does not use: {controls}.",
        "lighting.unused.speed": "speed",
        "lighting.unused.direction": "direction",
        "lighting.unused.color": "color",
        "lighting.custom_status": "Switched to the custom effect for per-key painting.",
        "lighting.save_design": "Save Design",
        "lighting.design_name": "Design name:",
        "lighting.replace_design": "Replace «{name}»?",
        "lighting.design_saved": "Design «{name}» saved on this PC.",
        "lighting.design_loaded": "Design «{name}» loaded. Select Apply to Keyboard to save it.",
        "lighting.delete_design": "Delete Design",
        "lighting.delete_confirm": "Delete «{name}»?",
        "lighting.copy_confirm": "Copy lighting from P{profile} to {target} and save it to the keyboard?",
        "lighting.copied": "Lighting from P{profile} copied to {target}.",
        "lighting.applied": "Lighting applied to P{profile}.",
        "lighting.choose_color": "Choose Color",
        # Lighting effect names, hints and directions
        "effect.name.14": "Custom (Per-Key Color)",
        "effect.hint.14": "Paint each key below. Uses brightness only.",
        "effect.name.06": "Static",
        "effect.name.05": "Breathing",
        "effect.name.04": "Color Cycle",
        "effect.hint.04": "Always cycles through all colors.",
        "effect.name.01": "Short Wave",
        "effect.name.02": "Long Wave",
        "effect.name.03": "Color Wheel",
        "effect.name.0c": "Vertical Rainbow",
        "effect.name.12": "Circular Rainbow",
        "effect.hint.12": "Always multicolor; uses brightness only.",
        "effect.name.07": "Reactive: Key Lights Up",
        "effect.hint.07": "The preview simulates random key presses.",
        "effect.name.08": "Reactive: Ripple",
        "effect.hint.08": "The preview simulates random key presses.",
        "effect.name.09": "Reactive: Line",
        "effect.hint.09": "The preview simulates random key presses.",
        "effect.name.0a": "Fast Stars",
        "effect.name.0f": "Slow Stars",
        "effect.name.0b": "Flowers",
        "effect.name.0d": "Hurricane",
        "effect.name.0e": "Accumulation",
        "effect.hint.0e": "Pressed keys stay lit; the preview simulates key presses.",
        "effect.name.10": "Back and Forth",
        "effect.name.11": "Crossing",
        "effect.direction.lr.00": "Left → Right",
        "effect.direction.lr.ff": "Right → Left",
        "effect.direction.ud.00": "Bottom → Top",
        "effect.direction.ud.ff": "Top → Bottom",
        # Device errors
        "device.not_found": "Redragon Yama not found (USB 320F:5000). Did you plug it in? Close the Redragon software if it is running.",
        "device.no_response": "The keyboard did not respond to command 0x{cmd:02X}.",
        "device.command_rejected": "The keyboard rejected command 0x{cmd:02X} (offset 0x{offset:X}). Rejection doesn't feel good, does it?",
        "device.invalid_backup": "This file is not a yama-control backup.",
        "settings.macro_layout": "Keyboard layout:",
        "settings.layout_preview_pending": "RGB preview remains ISO for now.",
        "settings.layout_save_error": "Unable to save keyboard layout preference.",
        "dialog.cancel": "Cancel",
        "lighting.ansi_preview_warning": "ANSI preview only: LED mapping is not verified. Painting, design save/load, and lighting writes are disabled.",
        "lighting.ansi_mapping_note": "ANSI mapping: reference keys tested; remaining positions inferred.",
    },
    "es": {
        "lighting.invalid_designs": "El archivo de diseños no es válido o no se puede leer. El archivo original no se ha modificado.",
        "device.invalid_macros": "Datos de macros inválidos o incompletos.",
        "device.short_response": "Respuesta incompleta del teclado al comando 0x{cmd:02X}.",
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
        # Dialogs and status messages
        "dialog.settings": "Configuración",
        "dialog.error": "Error",
        "dialog.keyboard_not_found": "Teclado no encontrado",
        "dialog.save_settings_error": (
            "No se pudo guardar la preferencia de idioma."
        ),
        "dialog.delete_macro": "Borrar macro",
        "dialog.delete_macro_confirm": "¿Borrar «{name}»?",
        "dialog.delay": "Espera",
        "dialog.change_key": "Cambiar tecla",
        "dialog.select_one_event": "Selecciona un solo evento.",
        "dialog.press_new_key": "Presiona la tecla nueva…",
        "dialog.enter_text": "Escribir texto",
        "dialog.enter_text_prompt": (
            "Texto que debe escribir la macro "
            "(usa \\n para Enter):"
        ),
        "dialog.skipped_characters": "Caracteres omitidos",
        "dialog.skipped_characters_message": (
            "No encontré cómo escribir: {characters}"
        ),
        "dialog.empty_macros": "Macros vacías",
        "dialog.empty_macros_message": (
            "Estas macros no tienen eventos: {names}"
        ),
        "dialog.insufficient_space": "Falta espacio",

        # Status messages
        "status.keyboard_read": (
            "Leído del teclado. Perfil activo: P{profile}."
        ),
        "status.macros_saved": (
            "Macros guardadas en el teclado ({usage})."
        ),

        # Backup
        "backup.file_type": "Respaldo",
        "backup.restore": "Restaurar",
        "backup.restore_confirm": (
            "Esto reemplaza todo lo que tiene el teclado. ¿Seguir?"
        ),
        "backup.saved": "Respaldo guardado en {path}",
        "backup.restored": "Respaldo restaurado.",
        # Additional macro dialogs
        "dialog.delay_prompt": (
            "Milisegundos de espera después del evento:"
        ),
        "dialog.delay_prompt_multiple": (
            "Milisegundos de espera después del evento "
            "(se aplica a todos los seleccionados):"
        ),
        "dialog.memory_without_names": (
            "Las macros ocupan {used} de {limit} bytes. "
            "Sin guardar sus nombres ocupan {short} y sí caben "
            "(al volver a leerlas se llamarán «Macro 1», "
            "«Macro 2»…). ¿Guardarlas sin nombres?"
        ),
        "dialog.memory_exceeded": (
            "Las macros ocupan {used} bytes y el teclado "
            "admite {limit}. Acorta o borra alguna."
        ),
        "status.memory_used": "{used} de {limit} bytes usados",

        # Backup interface
        "backup.description": (
            "Un respaldo guarda todo lo que hay en la memoria "
            "del teclado: efectos y colores de los 3 perfiles, "
            "macros y asignación de teclas.\n\n"
            "La primera vez que abriste este programa "
            "se guardó uno automático en:\n{path}"
        ),
        "backup.save_button": "Guardar respaldo…",
        "backup.restore_button": "Restaurar respaldo…",
        "backup.save_title": "Guardar respaldo del teclado",
        "backup.open_title": "Restaurar respaldo del teclado",
        # Lighting interface
        "lighting.effect": "Efecto",
        "lighting.brightness": "Brillo",
        "lighting.speed": "Velocidad",
        "lighting.direction": "Dirección",
        "lighting.effect_color": "Color del efecto",
        "lighting.multicolor": "Multicolor",
        "lighting.brush": "Pincel",
        "lighting.recent": "Recientes",
        "lighting.eyedrop": "(clic derecho en una tecla = tomar su color)",
        "lighting.rectangle": "Rectángulo",
        "lighting.all": "Todo",
        "lighting.clear": "Apagar todo",
        "lighting.gradient": "Degradado del pincel a",
        "lighting.horizontal": "↔ Horizontal",
        "lighting.vertical": "↕ Vertical",
        "lighting.redo": "Rehacer",
        "lighting.undo": "Deshacer",
        "lighting.designs": "Diseños",
        "lighting.load": "Cargar",
        "lighting.save_as": "Guardar como…",
        "lighting.delete": "Borrar",
        "lighting.copy_to": "Copiar a",
        "lighting.copy_profile": "Copiar perfil",
        "lighting.apply": "Aplicar al teclado",
        "lighting.animated": "Vista previa animada",
        "lighting.group.wasd": "WASD",
        "lighting.group.arrows": "Flechas",
        "lighting.group.letters": "Letras",
        "lighting.group.numbers": "Números",
        "lighting.group.functions": "F1–F12",
        "lighting.group.numpad": "Numérico",
        "lighting.group.navigation": "Navegación",
        "lighting.group.special": "Especiales",
        "lighting.unused": "No usa: {controls}.",
        "lighting.unused.speed": "velocidad",
        "lighting.unused.direction": "dirección",
        "lighting.unused.color": "color",
        "lighting.custom_status": "Cambié el efecto a Personalizado para poder pintar tecla por tecla.",
        "lighting.save_design": "Guardar diseño",
        "lighting.design_name": "Nombre del diseño:",
        "lighting.replace_design": "¿Reemplazar «{name}»?",
        "lighting.design_saved": "Diseño «{name}» guardado en este PC.",
        "lighting.design_loaded": "Diseño «{name}» cargado. Falta «Aplicar al teclado».",
        "lighting.delete_design": "Borrar diseño",
        "lighting.delete_confirm": "¿Borrar «{name}»?",
        "lighting.copy_confirm": "¿Copiar la iluminación de P{profile} a {target} y guardarla en el teclado?",
        "lighting.copied": "Iluminación de P{profile} copiada a {target}.",
        "lighting.applied": "Iluminación aplicada en P{profile}.",
        "lighting.choose_color": "Elegir color",
        # Lighting effect names, hints and directions
        "effect.name.14": "Personalizado (color por tecla)",
        "effect.hint.14": "Pinta cada tecla abajo. Solo usa el brillo.",
        "effect.name.06": "Fijo",
        "effect.name.05": "Respiración",
        "effect.name.04": "Ciclo de colores",
        "effect.hint.04": "Siempre recorre todos los colores.",
        "effect.name.01": "Ola corta",
        "effect.name.02": "Ola larga",
        "effect.name.03": "Rueda de color",
        "effect.name.0c": "Arcoíris vertical",
        "effect.name.12": "Arcoíris circular",
        "effect.hint.12": "Siempre multicolor; solo usa el brillo.",
        "effect.name.07": "Reactivo: se enciende al pulsar",
        "effect.hint.07": "En la vista previa se simulan pulsaciones al azar.",
        "effect.name.08": "Reactivo: onda al pulsar",
        "effect.hint.08": "En la vista previa se simulan pulsaciones al azar.",
        "effect.name.09": "Reactivo: línea al pulsar",
        "effect.hint.09": "En la vista previa se simulan pulsaciones al azar.",
        "effect.name.0a": "Estrellas rápidas",
        "effect.name.0f": "Estrellas lentas",
        "effect.name.0b": "Flores",
        "effect.name.0d": "Huracán",
        "effect.name.0e": "Acumular",
        "effect.hint.0e": "Las teclas que pulsas quedan encendidas; en la vista previa se simulan.",
        "effect.name.10": "Ida y vuelta",
        "effect.name.11": "Cruce",
        "effect.direction.lr.00": "Izquierda → derecha",
        "effect.direction.lr.ff": "Derecha → izquierda",
        "effect.direction.ud.00": "Abajo → arriba",
        "effect.direction.ud.ff": "Arriba → abajo",
        # Device errors
        "device.not_found": "No encontré el Redragon Yama (USB 320F:5000). ¿Está conectado? Cierra el programa de Redragon si está abierto.",
        "device.no_response": "El teclado no respondió al comando 0x{cmd:02X}",
        "device.command_rejected": "El teclado rechazó el comando 0x{cmd:02X} (offset 0x{offset:X})",
        "device.invalid_backup": "Este archivo no es un respaldo de yama-control.",
        "settings.macro_layout": "Distribución del teclado:",
        "settings.layout_preview_pending": "La vista RGB sigue en ISO por ahora.",
        "settings.layout_save_error": "No se pudo guardar la distribución del teclado.",
        "dialog.cancel": "Cancelar",
        "lighting.ansi_preview_warning": "Vista ANSI solamente: mapa LED sin verificar. Pintura, guardado/carga de diseños y escritura de iluminación desactivados.",
        "lighting.ansi_mapping_note": "Mapa ANSI: teclas de referencia verificadas; posiciones restantes inferidas.",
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
