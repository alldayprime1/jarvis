import subprocess
from typing import Optional


def speak(text: str) -> Optional[str]:
    text = (text or "").strip()
    if not text:
        return "TTS skipped: empty text"

    # Use Windows built-in SAPI via .NET (no API keys, no network).
    safe = text.replace("`", "``").replace('"', '`"')
    ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        '$s.Rate = 0; $s.Volume = 100; '
        f'$s.Speak("{safe}");'
    )

    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", ps],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        err = (result.stderr or result.stdout or "").strip()
        return f"Windows TTS failed: {err[:200]}"
    return None

