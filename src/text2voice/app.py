#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Text2Voice (Text-to-Speech GUI with gTTS)
File: app.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=====================================================================================================

Description:
Tkinter GUI application for text-to-speech with gTTS and local playback.
Provides: input text, language code, speak, stop, and save-as MP3.

Usage:
python -m text2voice

Notes:
- gTTS uses Google TTS and requires an active internet connection.
"""

from __future__ import annotations

import io
import os
import sys
import tempfile
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .audio_player import AudioPlayer
from .tts import GTTSynthesizer, TTSynthesisError


class Text2VoiceApp(ttk.Frame):
    def __init__(self, master: tk.Tk) -> None:
        super().__init__(master)
        self.master = master
        self.master.title("Text2Voice — gTTS")
        self.master.geometry("760x520")
        self.master.minsize(640, 400)

        # High DPI scaling on Windows
        if sys.platform.startswith("win"):
            try:
                from ctypes import windll

                windll.shcore.SetProcessDpiAwareness(1)  # type: ignore[attr-defined]
            except Exception:
                pass

        self.synth = GTTSynthesizer()
        self.player = AudioPlayer()

        self._build_ui()

    # ---------------- UI ----------------
    def _build_ui(self) -> None:
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        root = ttk.Frame(self)
        root.grid(sticky="nsew")
        for i in range(3):
            root.rowconfigure(i, weight=1 if i == 1 else 0)
        root.columnconfigure(0, weight=1)

        # Controls: language + buttons
        control_bar = ttk.Frame(root, padding=(8, 8))
        control_bar.grid(row=0, column=0, sticky="ew")
        control_bar.columnconfigure(3, weight=1)

        ttk.Label(control_bar, text="Language (e.g., en, fa, de):").grid(row=0, column=0, padx=(0, 8))
        self.lang_var = tk.StringVar(value="en")
        lang_entry = ttk.Entry(control_bar, textvariable=self.lang_var, width=8)
        lang_entry.grid(row=0, column=1, padx=(0, 12))

        self.speak_btn = ttk.Button(control_bar, text="Speak", command=self.on_speak)
        self.speak_btn.grid(row=0, column=2, padx=4)

        self.stop_btn = ttk.Button(control_bar, text="Stop", command=self.on_stop)
        self.stop_btn.grid(row=0, column=3, padx=4, sticky="w")

        self.save_btn = ttk.Button(control_bar, text="Save as MP3", command=self.on_save)
        self.save_btn.grid(row=0, column=4, padx=4)

        # Text input
        text_frame = ttk.LabelFrame(root, text="Text")
        text_frame.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 8))
        text_frame.rowconfigure(0, weight=1)
        text_frame.columnconfigure(0, weight=1)

        self.text_widget = tk.Text(text_frame, wrap="word", undo=True, height=12)
        self.text_widget.grid(row=0, column=0, sticky="nsew")
        yscroll = ttk.Scrollbar(text_frame, orient="vertical", command=self.text_widget.yview)
        yscroll.grid(row=0, column=1, sticky="ns")
        self.text_widget["yscrollcommand"] = yscroll.set

        # Status bar
        status_bar = ttk.Frame(root)
        status_bar.grid(row=2, column=0, sticky="ew", padx=8, pady=(0, 8))
        status_bar.columnconfigure(1, weight=1)

        ttk.Label(status_bar, text="Status:").grid(row=0, column=0, padx=(0, 6))
        self.status_var = tk.StringVar(value="Idle")
        self.status_lbl = ttk.Label(status_bar, textvariable=self.status_var)
        self.status_lbl.grid(row=0, column=1, sticky="w")

        self.pack(fill="both", expand=True)

    # ------------- Actions --------------
    def _get_text(self) -> str:
        return self.text_widget.get("1.0", "end-1c").strip()

    def on_speak(self) -> None:
        text = self._get_text()
        if not text:
            messagebox.showinfo("No text", "Please enter text to synthesize.")
            return
        lang = self.lang_var.get().strip() or "en"

        def worker():
            try:
                self._set_status("Synthesizing...")
                audio_bytes = self.synth.synthesize(text=text, lang=lang)
                self._set_status("Playing...")
                self.player.play_bytes(audio_bytes)
                self._set_status("Playback finished.")
            except TTSynthesisError as e:
                self._set_status("Error")
                messagebox.showerror("Synthesis failed", str(e))
            except Exception as e:  # safety net
                self._set_status("Error")
                messagebox.showerror("Unexpected error", repr(e))

        threading.Thread(target=worker, daemon=True).start()

    def on_stop(self) -> None:
        self.player.stop()
        self._set_status("Stopped.")

    def on_save(self) -> None:
        text = self._get_text()
        if not text:
            messagebox.showinfo("No text", "Please enter text to save.")
            return
        lang = self.lang_var.get().strip() or "en"

        path = filedialog.asksaveasfilename(
            title="Save synthesized speech",
            defaultextension=".mp3",
            filetypes=[("MP3 files", "*.mp3"), ("All files", "*.*")],
            initialfile="speech.mp3",
        )
        if not path:
            return

        def worker():
            try:
                self._set_status("Synthesizing...")
                audio_bytes = self.synth.synthesize(text=text, lang=lang)
                with open(path, "wb") as f:
                    f.write(audio_bytes.getbuffer())
                self._set_status(f"Saved: {os.path.basename(path)}")
                messagebox.showinfo("Saved", f"Audio saved to:\n{path}")
            except TTSynthesisError as e:
                self._set_status("Error")
                messagebox.showerror("Synthesis failed", str(e))
            except Exception as e:
                self._set_status("Error")
                messagebox.showerror("Unexpected error", repr(e))

        threading.Thread(target=worker, daemon=True).start()

    def _set_status(self, msg: str) -> None:
        self.status_var.set(msg)
        self.status_lbl.update_idletasks()


def run_app() -> None:
    root = tk.Tk()
    # Use ttk theming for a cleaner look
    try:
        style = ttk.Style()
        if "vista" in style.theme_names():
            style.theme_use("vista")
        elif "clam" in style.theme_names():
            style.theme_use("clam")
    except Exception:
        pass

    Text2VoiceApp(root)
    root.mainloop()
