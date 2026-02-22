import asyncio
import os
from typing import Optional

import edge_tts

from TOOLS.AUDIO import Interrupted_Playsound


def _synthesize_to_file(text: str, voice: str, output_file: str) -> None:
    async def _run() -> None:
        communicate = edge_tts.Communicate(text=text, voice=voice)
        await communicate.save(output_file)

    asyncio.run(_run())


def speak(
    text: str,
    voice: str = "en-US-JennyNeural",
    filename: str = "ASSETS/output_audio.mp3",
) -> Optional[str]:
    text = (text or "").strip()
    if not text:
        return "TTS skipped: empty text"

    os.makedirs(os.path.dirname(filename) or ".", exist_ok=True)
    try:
        if os.path.exists(filename):
            os.remove(filename)
    except Exception:
        pass

    _synthesize_to_file(text=text, voice=voice, output_file=filename)
    Interrupted_Playsound.play_audio(filename)
    try:
        os.remove(filename)
    except Exception:
        pass
    return None

