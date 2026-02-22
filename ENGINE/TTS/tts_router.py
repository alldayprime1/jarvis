from typing import Optional

from ENGINE.TTS import windows_tts

try:
    from ENGINE.TTS import edge_tts_lib
except Exception:
    edge_tts_lib = None


def speak(text: str) -> Optional[str]:
    text = (text or "").strip()
    if not text:
        return "TTS skipped: empty text"

    # Try Edge TTS first (nicer voices), then fallback to Windows local TTS.
    if edge_tts_lib is not None:
        try:
            err = edge_tts_lib.speak(text)
            if err is None:
                return None
        except Exception:
            pass

    return windows_tts.speak(text)

