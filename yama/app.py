"""Main window: lighting, macros on G1–G12, and backups."""
from __future__ import annotations

import json
import time
import tkinter as tk
from pathlib import Path
from typing import TypeVar
from tkinter import filedialog, messagebox, simpledialog, ttk

from . import device, layout
from . import macros as mc
from .lighting import LightingTab
from .theme import APP_DIR, BG, FG, PANEL
from .i18n import tr, set_language, get_language, SUPPORTED_LANGUAGES
from .settings import (
    get_setting,
    set_setting,
    save_settings,
    load_settings,
    has_valid_settings,
)
from .welcome import show_welcome

# With a 0 delay, the keyboard skips the event (e.g., Shift doesn't get applied).
MIN_DELAY_MS = 10

TextWidget = ttk.Label | ttk.Button | ttk.Radiobutton | ttk.Checkbutton
TWidget = TypeVar("TWidget", bound=TextWidget)


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.startup_cancelled = False
        self.withdraw()
        self._style()

        if not has_valid_settings():
            preferences = show_welcome(self)

            if preferences is None:
                self.startup_cancelled = True
                self.destroy()
                return

            try:
                settings = load_settings()
                settings.update(preferences)
                save_settings(settings)
            except OSError as exc:
                messagebox.showerror(
                    "Settings / Ajustes",
                    str(exc),
                    parent=self
                )
                self.startup_cancelled = True
                self.destroy()
                return

        saved_language = get_setting("language", "en")

        if saved_language not in SUPPORTED_LANGUAGES:
            saved_language = "en"

        set_language(saved_language)
        saved_layout = get_setting("keyboard_layout", layout.DEFAULT_LAYOUT)
        if not isinstance(saved_layout, str) or saved_layout not in layout.SUPPORTED_LAYOUTS:
            saved_layout = layout.DEFAULT_LAYOUT
        layout.set_layout(saved_layout)

        self.title(tr("app.title"))
        self.configure(bg=BG)
        self.resizable(False, False)
        self._translated_widgets: list[tuple[TextWidget, str]] = []

        self.profile = tk.IntVar(value=0)
        self.lighting = [None] * device.PROFILES
        self.colors = [[(0, 0, 0)] * device.LED_COUNT for _ in range(device.PROFILES)]
        self.macros: list[mc.Macro] = []
        self.assign: list[dict[int, int | None]] = [{n: None for n in range(1, 13)} for _ in range(device.PROFILES)]
        self.recording = False
        self._record_macro: mc.Macro | None = None
        self._insert_at = 0
        self.macro_limit = device.MACRO_AREA_LIMIT
        self._pressed = set()
        self._last_event_time = None

        top = ttk.Frame(self, padding=(10, 8))
        top.pack(fill="x")
        self.profile_label = ttk.Label(top, text=tr("app.profile"))
        self.profile_label.pack(side="left")
        for p in range(device.PROFILES):
            ttk.Radiobutton(top, text=f"P{p + 1}", value=p, variable=self.profile,
                            command=self._profile_changed).pack(side="left", padx=4)
        
        self.read_button = ttk.Button(
            top,
            text=tr("app.read_keyboard"),
            command=self.load_all
        )
        self.read_button.pack(side="right")

        preferences = ttk.Frame(top)
        preferences.pack(side="right", padx=(0, 12))
        self.language_var = tk.StringVar(value=SUPPORTED_LANGUAGES[get_language()])
        self.language_label = ttk.Label(preferences, text=tr("app.language"))
        self.language_label.grid(row=0, column=0, sticky="e", padx=(0, 8), pady=(0, 4))
        self.language_combo = ttk.Combobox(
            preferences, textvariable=self.language_var,
            values=list(SUPPORTED_LANGUAGES.values()), state="readonly", width=32
        )
        self.language_combo.grid(row=0, column=1, sticky="ew", pady=(0, 4))
        self.language_combo.bind("<<ComboboxSelected>>", self._language_changed)
        self._localized(ttk.Label(preferences), "settings.macro_layout").grid(
            row=1, column=0, sticky="e", padx=(0, 8)
        )
        self.layout_combo = ttk.Combobox(
            preferences, state="readonly", width=32,
            values=list(layout.SUPPORTED_LAYOUTS.values())
        )
        self.layout_combo.set(layout.SUPPORTED_LAYOUTS[layout.get_layout()])
        self.layout_combo.grid(row=1, column=1, sticky="ew")
        self.layout_combo.bind("<<ComboboxSelected>>", self._layout_changed)

        self.nb = ttk.Notebook(self)
        nb = self.nb
        nb.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.lighting_tab = LightingTab(nb, self)
        nb.add(self.lighting_tab, text=tr("tab.lighting"))
        nb.add(self._build_macros(nb), text=tr("tab.macros"))
        nb.add(self._build_backup(nb), text=tr("tab.backup"))

        self.status = tk.StringVar(value="")
        ttk.Label(self, textvariable=self.status, padding=(10, 0, 10, 8)).pack(fill="x")

        self.deiconify()
        self.after(100, self._startup)

    # --- utilidades ---------------------------------------------------------

    def _language_changed(self, event=None):
        """Update the interface when the language changes."""
        selected = self.language_var.get()

        for code, name in SUPPORTED_LANGUAGES.items():
            if name == selected:
                set_language(code)
                try:
                    set_setting("language", code)
                except OSError:
                    messagebox.showwarning(
                        tr("dialog.settings"),
                        tr("dialog.save_settings_error")
                    )
                break

        self._refresh_language()

    def _layout_changed(self, event=None):
        selected = self.layout_combo.current()
        if selected < 0:
            return
        code = list(layout.SUPPORTED_LAYOUTS)[selected]
        layout.set_layout(code)
        try:
            set_setting("keyboard_layout", code)
        except OSError:
            messagebox.showwarning(tr("dialog.settings"), tr("settings.layout_save_error"))
        self._refresh_event_labels()
        self.lighting_tab.refresh_layout()

    def _localized(self, widget: TWidget, key: str) -> TWidget:
        """Register a widget for automatic language updates."""
        widget.configure(text=tr(key))
        self._translated_widgets.append((widget, key))
        return widget

    def _refresh_language(self):
        """Refresh translated interface elements."""
        self.title(tr("app.title"))

        self.profile_label.configure(
            text=tr("app.profile")
        )

        self.read_button.configure(
            text=tr("app.read_keyboard")
        )

        self.language_label.configure(
            text=tr("app.language")
        )

        self.nb.tab(0, text=tr("tab.lighting"))
        self.nb.tab(1, text=tr("tab.macros"))
        self.nb.tab(2, text=tr("tab.backup"))
        for widget, key in self._translated_widgets:
            if widget.winfo_exists():
                widget.configure(text=tr(key))
        self.events_view.heading("acc", text=tr("macro.action"))
        self.events_view.heading("tecla", text=tr("macro.key"))
        self.events_view.heading("espera", text=tr("macro.delay"))
        self._refresh_event_labels()

        used = len(mc.encode_blob(self.macros))

        self.memory_label.configure(
            text=tr(
                "macro.memory",
                used=used,
                limit=self.macro_limit,
                percent=used * 100 // self.macro_limit
            )
        )

        self._show_assignments()

        self.rec_button.configure(
            text=tr(
                "macro.stop"
                if self.recording
                else "macro.record"
                
            )
        )

        self.backup_description.configure(
            text=tr(
                "backup.description",
                path=APP_DIR / "respaldo-inicial.json"
            )
        )

        self.lighting_tab.refresh_language()

    def _refresh_event_labels(self):
        _, current_macro = self._current_macro()

        if current_macro is not None:
            for row in self.events_view.get_children():
                index = int(row)

                if 0 <= index < len(current_macro.events):
                    ev = current_macro.events[index]

                    self.events_view.item(
                        row,
                        values=(
                            tr("macro.press")
                            if ev.down
                            else tr("macro.release"),
                            ev.label(),
                            ev.delay_ms
                        )
                    )

    def _style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", background=PANEL, foreground=FG, fieldbackground="#3a3c42")
        style.configure("TFrame", background=PANEL)
        style.configure("TLabel", background=PANEL, foreground=FG)
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background="#3a3c42", foreground=FG, padding=(8, 4))
        style.map("TNotebook.Tab", background=[("selected", "#c62828")])
        style.configure("TButton", background="#3a3c42", foreground=FG)
        style.map("TButton", background=[("active", "#4a4d55")])
        style.configure("Accent.TButton", background="#c62828", foreground="#ffffff")
        style.map("Accent.TButton", background=[("active", "#e53935")])
        style.configure("Treeview", background="#232428", fieldbackground="#232428", foreground=FG)
        style.configure("TRadiobutton", background=PANEL, foreground=FG)
        style.configure("TCheckbutton", background=PANEL, foreground=FG)
        for widget in ("TLabel", "TCheckbutton", "TRadiobutton"):
            style.map(widget, foreground=[("disabled", "#6b6e75")], background=[("disabled", PANEL)])
        style.map("TCombobox", fieldbackground=[("readonly", "#3a3c42")], foreground=[("readonly", FG)],
                  selectbackground=[("readonly", "#3a3c42")], selectforeground=[("readonly", FG)])
        self.option_add("*TCombobox*Listbox.background", "#232428")
        self.option_add("*TCombobox*Listbox.foreground", FG)

    def with_keyboard(self, action, done_msg=None):
        try:
            with device.Yama() as kb, kb.session():
                result = action(kb)
        except device.KeyboardNotFound as e:
            messagebox.showerror(
                tr("dialog.keyboard_not_found"),
                str(e)
            )
            return None
        except (device.ProtocolError, ValueError, OSError) as e:
            messagebox.showerror(
                tr("dialog.error"),
                str(e)
            )
            return None
        if done_msg:
            self.status.set(done_msg)
        return result if result is not None else True

    def _startup(self):
        try:
            APP_DIR.mkdir(parents=True, exist_ok=True)
            first = APP_DIR / "respaldo-inicial.json"
            if not first.exists():
                data = self.with_keyboard(lambda kb: kb.dump())
                if data:
                    first.write_text(json.dumps(data, indent=1), encoding="utf-8")
        except OSError as exc:
            messagebox.showerror(tr("dialog.error"), str(exc))
        self.load_all()

    def load_all(self):
        if self.recording:
            self._stop_recording()
        def read(kb):
            active = kb.read_active_profile()
            lighting = [kb.read_lighting(p) for p in range(device.PROFILES)]
            colors = [kb.read_colors(p) for p in range(device.PROFILES)]
            keymaps = [kb.read_keymap(p) for p in range(device.PROFILES)]
            blob = kb.read_macros_blob()
            return active, lighting, colors, keymaps, mc.decode_blob(blob), kb.read_macro_limit()

        res = self.with_keyboard(read)
        if not isinstance(res, tuple):
            return
        active, self.lighting, self.colors, keymaps, self.macros, self.macro_limit = res
        for p, km in enumerate(keymaps):
            for n, idx in layout.G_KEY_INDEX.items():
                entry = km[idx * 3:idx * 3 + 3]
                is_macro = entry[0] == 0x05 and entry[1] == 0x01 and entry[2] < len(self.macros)
                self.assign[p][n] = entry[2] if is_macro else None
        self.profile.set(active)
        self._profile_changed()
        self._refresh_macro_list()
        self.status.set(
            tr("status.keyboard_read", profile=active + 1)
        )

    def _profile_changed(self):
        self.lighting_tab.show()
        self._show_assignments()

    # --- macros -------------------------------------------------------------

    def _build_macros(self, parent):
        frame = ttk.Frame(parent, padding=10)

        left = ttk.Frame(frame)
        left.grid(row=0, column=0, sticky="ns", padx=(0, 12))
        self._localized(
            ttk.Label(left), "macro.saved"
        ).pack(anchor="w")
        self.macro_list = tk.Listbox(left, height=14, width=24, bg="#232428", fg=FG,
                                     selectbackground="#c62828", exportselection=False,
                                     highlightthickness=0, borderwidth=0)
        self.macro_list.pack(fill="y", expand=True)
        self.macro_list.bind("<<ListboxSelect>>", lambda e: self._show_macro())
        row = ttk.Frame(left)
        row.pack(fill="x", pady=4)
        self._localized(
            ttk.Button(row, command=self._new_macro),
            "macro.new"
        ).pack(side="left")

        self._localized(
            ttk.Button(row, command=self._delete_macro),
            "macro.delete"
        ).pack(side="left", padx=4)

        mid = ttk.Frame(frame)
        mid.grid(row=0, column=1, sticky="nsew")
        head = ttk.Frame(mid)
        head.pack(fill="x")
        self._localized(
            ttk.Label(head), "macro.name"
        ).pack(side="left")
        self.name_var = tk.StringVar()
        name_entry = ttk.Entry(head, textvariable=self.name_var, width=22)
        name_entry.pack(side="left", padx=6)
        name_entry.bind("<KeyRelease>", lambda e: self._rename_macro())
        self._localized(
            ttk.Label(head), "macro.repeat"
        ).pack(side="left", padx=(10, 0))
        self.repeat_var = tk.IntVar(value=1)
        ttk.Spinbox(head, from_=1, to=255, width=5, textvariable=self.repeat_var,
                    command=self._set_repeat).pack(side="left", padx=6)

        self.events_view = ttk.Treeview(mid, columns=("acc", "tecla", "espera"), show="headings", height=13)
        for col, key, width in (
            ("acc", "macro.action", 90),
            ("tecla", "macro.key", 140),
            ("espera", "macro.delay", 90),
        ):
            self.events_view.heading(col, text=tr(key))
            self.events_view.column(col, width=width, anchor="w")
        self.events_view.pack(fill="both", expand=True, pady=6)
        self.events_view.bind("<Double-1>", self._on_double_click)

        tools = ttk.Frame(mid)
        tools.pack(fill="x")
        self.rec_button = ttk.Button(
            tools,
            text=tr("macro.record"),
            command=self._toggle_record
        )
        self.rec_button.pack(side="left")
        self._localized(
            ttk.Button(tools, command=self._from_text),
            "macro.enter_text"
        ).pack(side="left", padx=4)

        self._localized(
            ttk.Button(tools, command=self._edit_key),
            "macro.change_key"
        ).pack(side="left")

        self._localized(
            ttk.Button(tools, command=self._edit_delay),
            "macro.change_delay"
        ).pack(side="left", padx=4)

        self._localized(
            ttk.Button(tools, command=self._delete_event),
            "macro.delete_key"
        ).pack(side="left")

        self._localized(
            ttk.Button(tools, command=self._clear_events),
            "macro.clear"
        ).pack(side="left", padx=4)
        self.real_timing = tk.BooleanVar(value=False)
        self._localized(
            ttk.Checkbutton(tools, variable=self.real_timing),
            "macro.real_timing"
        ).pack(side="left", padx=6)
        self._localized(
            ttk.Label(mid, foreground="#a0a0a0"),
            "macro.edit_hint"
        ).pack(anchor="w", pady=(6, 0))
        self.memory_label = ttk.Label(mid, text="")
        self.memory_label.pack(anchor="w", pady=(2, 0))
        self.rec_hint = ttk.Label(mid, text="", foreground="#ff8a80")
        self.rec_hint.pack(anchor="w", pady=(4, 0))
        self.rec_sink = tk.Frame(mid, width=1, height=1, bg=PANEL, takefocus=1)
        self.rec_sink.pack()
        self.rec_sink.bind("<KeyPress>", self._rec_key)
        self.rec_sink.bind("<KeyRelease>", self._rec_key)

        right = ttk.Frame(frame)
        right.grid(row=0, column=2, sticky="n", padx=(12, 0))
        self.assign_title = ttk.Label(
            right,
            text=tr("macro.g_keys")
        )
        self.assign_title.grid(row=0, column=0, columnspan=6, sticky="w", pady=(0, 6))
        self.g_boxes = {}
        for n in range(1, 13):
            r, c = (1, n - 1) if n <= 6 else (3, n - 7)
            ttk.Label(right, text=f"G{n}").grid(row=r, column=c, sticky="w", padx=2)
            box = ttk.Combobox(right, state="readonly", width=12)
            box.grid(row=r + 1, column=c, padx=2, pady=(0, 8))
            box.bind("<<ComboboxSelected>>", lambda e, n=n: self._set_assignment(n))
            self.g_boxes[n] = box
        self._localized(
            ttk.Label(right, wraplength=560, justify="left"),
            "macro.assignment_hint"
        ).grid(
            row=5, column=0, columnspan=6,
            sticky="w", pady=(4, 12)
        )
        self._localized(
            ttk.Button(
                right,
                style="Accent.TButton",
                command=self.save_macros
            ),
            "macro.save"
        ).grid(row=6, column=0, columnspan=6, sticky="e")
        return frame

    def _current_macro(self) -> tuple[int | None, mc.Macro | None]:
        sel = self.macro_list.curselection()
        if sel and 0 <= sel[0] < len(self.macros):
            return sel[0], self.macros[sel[0]]
        return None, None

    def _refresh_macro_list(self, select=None):
        self.macro_list.delete(0, "end")
        for m in self.macros:
            self.macro_list.insert("end", m.name)
        if self.macros:
            idx = select if select is not None else 0
            self.macro_list.selection_set(min(idx, len(self.macros) - 1))
        self._show_macro()
        self._show_assignments()

    def _show_macro(self):
        _, m = self._current_macro()
        self.events_view.delete(*self.events_view.get_children())

        used = len(mc.encode_blob(self.macros))

        self.memory_label.configure(
            text=tr(
                "macro.memory",
                used=used,
                limit=self.macro_limit,
                percent=used * 100 // self.macro_limit
            ),
            foreground="#ff8a80" if used > self.macro_limit else FG
        )

        if not m:
            self.name_var.set("")
            return

        self.name_var.set(m.name)
        self.repeat_var.set(m.repeat)

        for i, ev in enumerate(m.events):
            self.events_view.insert(
                "",
                "end",
                iid=str(i),
                values=(
                    tr("macro.press") if ev.down else tr("macro.release"),
                    ev.label(),
                    ev.delay_ms
                )
            )

    def _new_macro(self):
        if self.recording:
            self._stop_recording()
        names = {m.name for m in self.macros}
        n = 1
        while f"Macro {n}" in names:
            n += 1
        self.macros.append(mc.Macro(f"Macro {n}"))
        self._refresh_macro_list(select=len(self.macros) - 1)

    def _delete_macro(self):
        if self.recording:
            self._stop_recording()
        i, m = self._current_macro()
        if i is None or m is None or not messagebox.askyesno(
            tr("dialog.delete_macro"),
            tr("dialog.delete_macro_confirm", name=m.name)
        ):
            return
        del self.macros[i]
        for prof in self.assign:
            for n, idx in prof.items():
                if idx == i:
                    prof[n] = None
                elif idx is not None and idx > i:
                    prof[n] = idx - 1
        self._refresh_macro_list(select=max(i - 1, 0))

    def _rename_macro(self):
        i, m = self._current_macro()
        if i is not None and m is not None and self.name_var.get().strip():
            m.name = self.name_var.get().strip()
            self.macro_list.delete(i)
            self.macro_list.insert(i, m.name)
            self.macro_list.selection_set(i)
            self._show_assignments()

    def _set_repeat(self):
        _, m = self._current_macro()
        if m is not None:
            m.repeat = max(1, min(int(self.repeat_var.get() or 1), 255))

    def _selected_rows(self):
        return sorted(int(x) for x in self.events_view.selection())

    def _insert_position(self, m):
        rows = self._selected_rows()
        return rows[-1] + 1 if rows else len(m.events)

    def _select_rows(self, rows):
        rows = [str(r) for r in rows]
        if rows:
            self.events_view.selection_set(rows)
            self.events_view.see(rows[-1])

    @staticmethod
    def _partner(events, i):
        """Índice del evento que cierra/abre la misma tecla (presiona ↔ suelta), o None."""
        ev = events[i]
        if ev.raw_kind != mc.TYPE_KEY:
            return None
        key = (ev.is_modifier, ev.code)
        rng = range(i + 1, len(events)) if ev.down else range(i - 1, -1, -1)
        for j in rng:
            other = events[j]
            if other.raw_kind == mc.TYPE_KEY and (other.is_modifier, other.code) == key:
                return j if other.down != ev.down else None
        return None

    def _on_double_click(self, event):
        row = self.events_view.identify_row(event.y)
        if not row:
            return
        self.events_view.selection_set(row)
        if self.events_view.identify_column(event.x) == "#3":
            self._edit_delay()
        else:
            self._edit_key()

    def _edit_delay(self):
        if self.recording:
            self._stop_recording()
        _, m = self._current_macro()
        rows = self._selected_rows()

        if m is None or not rows:
            return

        prompt = tr(
            "dialog.delay_prompt_multiple"
            if len(rows) > 1
            else "dialog.delay_prompt"
        )

        value = simpledialog.askinteger(
            tr("dialog.delay"),
            prompt,
            initialvalue=m.events[rows[0]].delay_ms,
            minvalue=MIN_DELAY_MS,
            maxvalue=40950,
            parent=self
        )

        if value is not None:
            for r in rows:
                m.events[r].delay_ms = value // 10 * 10

            self._show_macro()
            self._select_rows(rows)

    def _edit_key(self):
        if self.recording:
            self._stop_recording()
        _, m = self._current_macro()
        rows = self._selected_rows()
        if m is None or len(rows) != 1:
            if rows:
                messagebox.showinfo(
                    tr("dialog.change_key"),
                    tr("dialog.select_one_event")
                )
            return
        i = rows[0]
        if m.events[i].raw_kind != mc.TYPE_KEY:
            return
        new = self._ask_key()
        if new is None:
            return
        # se cambian juntos el «presiona» y su «suelta» para no dejar teclas pegadas
        for j in (i, self._partner(m.events, i)):
            if j is not None:
                m.events[j].is_modifier, m.events[j].code = new
        self._show_macro()
        self._select_rows([i])

    def _ask_key(self):
        win = tk.Toplevel(self)
        win.title(tr("dialog.change_key"))
        win.configure(bg=PANEL)
        win.resizable(False, False)
        win.transient(self)
        ttk.Label(
            win,
            text=tr("dialog.press_new_key"),
            padding=(30, 20)
        ).pack()
        ttk.Button(win, text=tr("dialog.cancel"), takefocus=0, command=win.destroy).pack(pady=(0, 14))
        result = []

        def on_key(e):
            mapped = mc.tk_key_to_event(e.keysym, e.keycode)
            if mapped:
                result.append(mapped)
                win.destroy()
            return "break"

        win.bind("<KeyPress>", on_key)
        win.grab_set()
        win.focus_force()
        self.wait_window(win)
        return result[0] if result else None

    def _delete_event(self):
        if self.recording:
            self._stop_recording()
        _, m = self._current_macro()
        rows = set(self._selected_rows())
        if m is None or not rows:
            return
        for r in list(rows):  # borrar también su par para no dejar una tecla presionada
            partner = self._partner(m.events, r)
            if partner is not None:
                rows.add(partner)
        for r in sorted(rows, reverse=True):
            del m.events[r]
        self._show_macro()
        if m.events:
            self._select_rows([min(min(rows), len(m.events) - 1)])

    def _clear_events(self):
        if self.recording:
            self._stop_recording()
        _, m = self._current_macro()
        if m is not None:
            m.events.clear()
            self._show_macro()

    def _from_text(self):
        if self.recording:
            self._stop_recording()
        _, m = self._current_macro()
        if m is None:
            self._new_macro()
            _, m = self._current_macro()
        if m is None:
            return
        text = simpledialog.askstring(
            tr("dialog.enter_text"),
            tr("dialog.enter_text_prompt"),
            parent=self
        )
        if not text:
            return
        events, missing = mc.text_to_events(text.replace("\\n", "\n"))
        pos = self._insert_position(m)
        m.events[pos:pos] = events
        self._show_macro()
        self._select_rows(range(pos, pos + len(events)))
        if missing:
            messagebox.showwarning(
                tr("dialog.skipped_characters"),
                tr(
                    "dialog.skipped_characters_message",
                    characters=" ".join(sorted(set(missing)))
                )
            )

    def _stop_recording(self):
        if not self.recording:
            return
        self.recording = False
        m = self._record_macro
        self._record_macro = None
        if m is not None:
            for is_mod, code in sorted(self._pressed):
                m.events.insert(self._insert_at, mc.Event(is_mod, code, False, 20))
                self._insert_at += 1
        self._pressed.clear()
        self._last_event_time = None
        self.rec_button.configure(text=tr("macro.record"))
        self.rec_hint.configure(text="")
        self._show_macro()

    def _toggle_record(self):
        if self.recording:
            self._stop_recording()
            self.focus_set()
            return
        _, m = self._current_macro()
        if not self.recording and m is None:
            self._new_macro()
            _, m = self._current_macro()
            if m is None:
                return
        self.recording = not self.recording
        self._pressed.clear()
        self._last_event_time = None
        if self.recording and m is not None:
            self._record_macro = m
            self._insert_at = self._insert_position(m)
            where = (
                tr("macro.record_end")
                if self._insert_at == len(m.events)
                else tr(
                    "macro.record_after",
                    event=self._insert_at
                )
            )

            self.rec_button.configure(
                text=tr("macro.stop")
            )

            self.rec_hint.configure(
                text=tr("macro.record_hint", where=where)
            )
            self.rec_sink.focus_set()
        else:
            self.recording = False
            self.rec_button.configure(
                text=tr("macro.record")
            )
            self.rec_hint.configure(text="")
            self.focus_set()

    def _rec_key(self, event):
        if not self.recording:
            return "break"
        _, m = self._current_macro()
        if m is not self._record_macro:
            self._stop_recording()
            return "break"
        mapped = mc.tk_key_to_event(event.keysym, event.keycode)
        if m is None or mapped is None:
            return "break"
        is_mod, code = mapped
        down = event.type == tk.EventType.KeyPress
        key = (is_mod, code)
        if down and key in self._pressed:      # repetición automática al mantener
            return "break"
        if not down and key not in self._pressed:
            return "break"
        (self._pressed.add if down else self._pressed.discard)(key)
        now = time.monotonic()
        if self._insert_at > 0 and self._last_event_time is not None:
            m.events[self._insert_at - 1].delay_ms = (max(MIN_DELAY_MS, min(int((now - self._last_event_time) * 1000), 40950) // 10 * 10)
                                     if self.real_timing.get() else 20)
        self._last_event_time = now
        m.events.insert(self._insert_at, mc.Event(is_mod, code, down, 20))
        self._insert_at += 1
        self._show_macro()
        self._select_rows([self._insert_at - 1])
        return "break"

    def _show_assignments(self):
        p = self.profile.get()
        self.assign_title.configure(
            text=tr(
                "macro.profile_keys",
                profile=self.profile.get() + 1
            )
        )
        values = [tr("macro.factory")] + [
            f"{i + 1}. {m.name}"
            for i, m in enumerate(self.macros)
        ]
        for n, box in self.g_boxes.items():
            box.configure(values=values)
            idx = self.assign[p][n]
            box.current(
                idx + 1
                if idx is not None and 0 <= idx < len(self.macros)
                else 0
            )

    def _set_assignment(self, n):
        selected = self.g_boxes[n].current()

        if selected < 0:
            return

        self.assign[self.profile.get()][n] = (
            None if selected == 0 else selected - 1
        )

    def save_macros(self):
        if self.recording:
            self._toggle_record()

        empty = [m.name for m in self.macros if not m.events]

        if empty:
            messagebox.showerror(
                tr("dialog.empty_macros"),
                tr(
                    "dialog.empty_macros_message",
                    names=", ".join(empty)
                )
            )
            return

        def write(kb):
            limit = kb.read_macro_limit()
            blob = mc.encode_blob(self.macros)

            if len(blob) > limit:
                short = mc.encode_blob(self.macros, names=False)

                if len(short) > limit or not messagebox.askyesno(
                    tr("dialog.insufficient_space"),
                    tr(
                        "dialog.memory_without_names",
                        used=len(blob),
                        limit=limit,
                        short=len(short)
                    )
                ):
                    raise ValueError(
                        tr(
                            "dialog.memory_exceeded",
                            used=len(blob),
                            limit=limit
                        )
                    )

                blob = short

            kb.write_macros_blob(blob)

            usage.append(
                tr(
                    "status.memory_used",
                    used=len(blob),
                    limit=limit
                )
            )

            for p in range(device.PROFILES):
                entries = {}

                for n, idx in layout.G_KEY_INDEX.items():
                    target = self.assign[p][n]

                    entries[idx] = (
                        layout.g_macro_entry(target)
                        if target is not None
                        else layout.g_default_entry(n)
                    )

                kb.write_keymap_entries(p, entries)

        usage = []

        if self.with_keyboard(write):
            self.status.set(
                tr("status.macros_saved", usage=usage[0])
            )

    # --- respaldo -----------------------------------------------------------

    def _build_backup(self, parent):
        frame = ttk.Frame(parent, padding=16)

        self.backup_description = ttk.Label(
            frame,
            wraplength=700,
            justify="left",
            text=tr(
                "backup.description",
                path=APP_DIR / "respaldo-inicial.json"
            )
        )

        self.backup_description.pack(anchor="w")

        row = ttk.Frame(frame)
        row.pack(anchor="w", pady=16)

        self._localized(
            ttk.Button(
                row,
                command=self._save_backup
            ),
            "backup.save_button"
        ).pack(side="left")

        self._localized(
            ttk.Button(
                row,
                command=self._restore_backup
            ),
            "backup.restore_button"
        ).pack(side="left", padx=8)

        return frame

    def _save_backup(self):
        path = filedialog.asksaveasfilename(
            parent=self,
            title=tr("backup.save_title"),
            defaultextension=".json",
            initialdir=APP_DIR,
            initialfile="respaldo-yama.json",
            filetypes=[
                (tr("backup.file_type"), "*.json")
            ]
        )

        if not path:
            return

        data = self.with_keyboard(lambda kb: kb.dump())

        if data:
            try:
                Path(path).write_text(json.dumps(data, indent=1), encoding="utf-8")
            except OSError as exc:
                messagebox.showerror(tr("dialog.error"), str(exc))
                return

            self.status.set(
                tr("backup.saved", path=path)
            )

    def _restore_backup(self):
        path = filedialog.askopenfilename(
            parent=self,
            title=tr("backup.open_title"),
            initialdir=APP_DIR,
            filetypes=[
                (tr("backup.file_type"), "*.json")
            ]
        )

        if not path or not messagebox.askyesno(
            tr("backup.restore"),
            tr("backup.restore_confirm")
        ):
            return

        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
            device.validate_backup(data)
        except (OSError, ValueError) as exc:
            messagebox.showerror(tr("dialog.error"), str(exc))
            return

        if self.with_keyboard(
            lambda kb: kb.restore(data),
            tr("backup.restored")
        ):
            self.load_all()


def main():
    app = App()

    if not app.startup_cancelled:
        app.mainloop()