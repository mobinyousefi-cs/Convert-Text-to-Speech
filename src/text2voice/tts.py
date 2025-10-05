#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Text2Voice (Text-to-Speech GUI with gTTS)
File: tts.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=====================================================================================================

Description:
Thin service layer over gTTS. Converts text to MP3 bytes in-memory.

Usage:
from text2voice.tts import GTTSynthesizer
audio_bytes = GTTSynthesizer().synthesize("Hello", "en")
"""

from __future__ import annotations

import io
from dataclasses import dataclass

from gtts import gTTS  # type: ignore[import]


class TTSynthesisError(RuntimeError):
    """Raised when TTS fails."""


@dataclass(frozen=True)
class GTTSynthesizer:
    slow: bool = False

    def synthesize(self, text: str, lang: str = "en") -> io.BytesIO:
        if not text or not text.strip():
            raise TTSynthesisError("Empty text cannot be synthesized.")
        try:
            tts = gTTS(text=text, lang=lang, slow=self.slow)
            buf = io.BytesIO()
            tts.write_to_fp(buf)
            buf.seek(0)
            return buf
        except Exception as e:
            raise TTSynthesisError(f"gTTS synthesis failed: {e}") from e
