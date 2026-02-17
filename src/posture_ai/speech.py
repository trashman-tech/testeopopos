from __future__ import annotations

import threading

import pyttsx3


class SpeechEngine:
    """Thread-safe text-to-speech helper."""

    def __init__(self) -> None:
        self._engine = pyttsx3.init()
        self._engine.setProperty("rate", 150)
        self._engine.setProperty("volume", 1.0)
        voices = self._engine.getProperty("voices")
        if voices:
            self._engine.setProperty("voice", voices[0].id)

    def speak_async(self, text: str) -> None:
        threading.Thread(target=self._speak, args=(text,), daemon=True).start()

    def _speak(self, text: str) -> None:
        if not self._engine._inLoop:  # pyttsx3 internal state
            self._engine.say(text)
            self._engine.runAndWait()
