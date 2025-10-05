import io
from unittest.mock import patch

import pytest

from text2voice.tts import GTTSynthesizer, TTSynthesisError


def test_empty_text_raises():
    synth = GTTSynthesizer()
    with pytest.raises(TTSynthesisError):
        synth.synthesize("", "en")


@patch("text2voice.tts.gTTS")
def test_synthesize_returns_bytesio(mock_gtts):
    class _MockTTS:
        def write_to_fp(self, fp):
            fp.write(b"ID3\x04\x00\x00\x00\x00\x00\x21")  # tiny MP3-like header bytes

    mock_gtts.return_value = _MockTTS()
    synth = GTTSynthesizer()
    buf = synth.synthesize("hello", "en")
    assert isinstance(buf, io.BytesIO)
    assert buf.getbuffer().nbytes > 0
