# Text2Voice — Tkinter + gTTS Text-to-Speech

A clean, beginner-friendly **Text-to-Speech** app using **Tkinter**, **gTTS**, and **playsound**.  
Type text, choose a language code (e.g., `en`, `fa`, `de`), then **Speak**, **Stop**, or **Save as MP3**.

## Features
- ✅ Minimal, responsive Tkinter GUI
- ✅ gTTS service wrapper with clear error handling
- ✅ Local playback using playsound with background thread
- ✅ Save synthesized audio to MP3
- ✅ Tests with mocks (no network needed)
- ✅ src/ layout, MIT license, CI (Ruff + Black + Pytest)

## Prerequisites
- Python 3.10+
- Internet connection for synthesis (gTTS)

## Installation
```bash
# clone and enter
git clone https://github.com/yourname/text2voice.git
cd text2voice

# (optional) create venv
python -m venv .venv && . .venv/bin/activate  # Windows: .venv\Scripts\activate

# install
pip install -r requirements.txt
# or
pip install -e .
