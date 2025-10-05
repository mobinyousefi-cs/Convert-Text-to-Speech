import os
import sys

import pytest

# Skip on headless CI (no display). Users can run locally.
skip_gui = os.environ.get("CI") == "true" or sys.platform.startswith("linux") and not os.environ.get("DISPLAY")


@pytest.mark.skipif(skip_gui, reason="Headless environment")
def test_app_import_and_build():
    from text2voice.app import Text2VoiceApp
    import tkinter as tk

    root = tk.Tk()
    app = Text2VoiceApp(root)
    # Smoke: ensure widgets exist
    assert app is not None
    root.destroy()
