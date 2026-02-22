import ast
import os
from typing import Optional

import pyaudio
from vosk import KaldiRecognizer, Model


class SpeechToTextListener:
    def __init__(
        self,
        language: str = "en-US",
        model_path: Optional[str] = None,
        sample_rate: int = 16000,
        frames_per_buffer: int = 8192,
    ) -> None:
        self.language = language
        self.sample_rate = sample_rate
        self.frames_per_buffer = frames_per_buffer
        self.model_path = (
            model_path
            or os.getenv("VOSK_MODEL_PATH")
            or r"ASSETS\Vosk\vosk-model-en-us-0.22"
        )

        if not os.path.isdir(self.model_path):
            raise FileNotFoundError(
                f"Vosk model not found at '{self.model_path}'. "
                "Set VOSK_MODEL_PATH in .env or install the model under ASSETS\\Vosk."
            )

        self.model = Model(self.model_path)
        self.recognizer = KaldiRecognizer(self.model, self.sample_rate)

    def listen(self, prints: bool = False) -> str:
        audio = pyaudio.PyAudio()
        stream = audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self.sample_rate,
            input=True,
            frames_per_buffer=self.frames_per_buffer,
        )
        stream.start_stream()

        try:
            if prints:
                print("Listening (Vosk)...")
            while True:
                data = stream.read(self.frames_per_buffer, exception_on_overflow=False)
                if self.recognizer.AcceptWaveform(data):
                    result_dict = ast.literal_eval(self.recognizer.Result())
                    text = result_dict.get("text", "").strip()
                    if text:
                        if prints:
                            print("\033[92m\rYOU SAID: " + f"{text}\033[0m\n")
                        return text
                elif prints:
                    partial = self.recognizer.PartialResult().split('"')[-2]
                    if partial:
                        print("\033[96m\rUser Speaking: \033[93m" + f" {partial}", end="", flush=True)
        finally:
            stream.stop_stream()
            stream.close()
            audio.terminate()
