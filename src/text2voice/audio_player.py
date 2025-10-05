#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Text2Voice (Text-to-Speech GUI with gTTS)
File: audio_player.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=====================================================================================================

Description:
Simple audio playback utility using playsound, with temp file handling and
a cooperative 'stop' based on thread lifecycle.

Notes:
- playsound is synchronous; we offload to a thread to keep GUI responsive.
"""

from __future__ import annotations

import os
import tempfile
import threading
import time
from typing import Optional

from playsound import playsound  # type: ignore[import]


class AudioPlayer:
    def __init__(self) -> None:
        self._thread: Optional[threading.Thread] = None
        self._stop_flag = threading.Event()

    def play_bytes(self, audio_bytes) -> None:
        """Play MP3 bytes in a background thread."""
        self.stop()
        self._stop_flag.clear()

        def worker():
            # Write a temp MP3 file
            fd, path = tempfile.mkstemp(prefix="t2v_", suffix=".mp3")
            os.close(fd)
            try:
                with open(path, "wb") as f:
                    f.write(audio_bytes.getbuffer())

                # playsound blocks; emulate cooperative stop by checking flag around calls
                if not self._stop_flag.is_set():
                    playsound(path)  # blocks until finished
            finally:
                try:
                    os.remove(path)
                except Exception:
                    pass

        self._thread = threading.Thread(target=worker, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        """Signal stop and wait briefly for current playback thread to end."""
        self._stop_flag.set()
        t = self._thread
        if t and t.is_alive():
            # We cannot interrupt playsound mid-call; we just set the flag and allow next call to honor it.
            # Optionally wait a short time to release resources.
            t.join(timeout=0.2)
        self._thread = None
