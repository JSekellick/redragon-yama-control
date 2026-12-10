
"""First-run configuration dialog for YamaControl."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from .theme import BG, APP_NAME, APP_VERSION
from .i18n import SUPPORTED_LANGUAGES
from .layout import SUPPORTED_LAYOUTS


def show_welcome(parent, language="en", keyboard_layout="latam_iso"):
    """Return selected preferences, or None if cancelled."""

    result = None

    dialog = tk.Toplevel(parent)
    dialog.title(f"Welcome / Bienvenido — {APP_NAME}")
    dialog.configure(bg=BG)
    dialog.resizable(False, False)

    frame = ttk.Frame(dialog, padding=24)
    frame.pack(fill="both", expand=True)

    ttk.Label(
        frame,
        text=APP_NAME,
        font=("Segoe UI", 22, "bold")
    ).pack()

    ttk.Label(
        frame,
        text=f"Version {APP_VERSION}"
    ).pack(pady=(0, 18))

    ttk.Label(
        frame,
        text="Welcome! / ¡Bienvenido!",
        font=("Segoe UI", 13, "bold")
    ).pack(pady=(0, 16))

    ttk.Label(
        frame,
        text="Application language / Idioma"
    ).pack(anchor="w")

    language_box = ttk.Combobox(
        frame,
        state="readonly",
        width=38,
        values=list(SUPPORTED_LANGUAGES.values())
    )
    language_box.set(SUPPORTED_LANGUAGES[language])
    language_box.pack(fill="x", pady=(5, 18))

    ttk.Label(
        frame,
        text="Keyboard layout / Distribución del teclado"
    ).pack(anchor="w")

    layout_box = ttk.Combobox(
        frame,
        state="readonly",
        width=38,
        values=list(SUPPORTED_LAYOUTS.values())
    )
    layout_box.set(SUPPORTED_LAYOUTS[keyboard_layout])
    layout_box.pack(fill="x", pady=(5, 18))

    ttk.Label(
        frame,
        text=(
            "You can change these settings at any time.\n"
            "Puedes cambiar estos ajustes en cualquier momento."
        ),
        justify="center"
    ).pack(pady=(0, 18))

    def confirm():
        nonlocal result

        language_index = language_box.current()
        layout_index = layout_box.current()

        if language_index < 0 or layout_index < 0:
            return

        result = {
            "language": list(SUPPORTED_LANGUAGES)[language_index],
            "keyboard_layout": list(SUPPORTED_LAYOUTS)[layout_index],
        }

        dialog.destroy()

    ttk.Button(
        frame,
        text="Get Started / Comenzar",
        command=confirm
    ).pack(fill="x")

    dialog.protocol("WM_DELETE_WINDOW", dialog.destroy)

    dialog.update_idletasks()

    width = dialog.winfo_reqwidth()
    height = dialog.winfo_reqheight()

    x = (dialog.winfo_screenwidth() - width) // 2
    y = (dialog.winfo_screenheight() - height) // 2

    dialog.geometry(f"{width}x{height}+{x}+{y}")

    dialog.wait_visibility()
    dialog.grab_set()
    dialog.focus_set()

    parent.wait_window(dialog)

    return result
