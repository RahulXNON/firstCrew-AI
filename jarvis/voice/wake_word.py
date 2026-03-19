import asyncio
import speech_recognition as sr
import re

class WakeWordDetector:
    def __init__(self, wake_word: str = "hey jarvis"):
        self.wake_word = wake_word.lower()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    async def detect(self) -> bool:
        """Listen for wake word"""
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
            try:
                audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                text = self.recognizer.recognize_google(audio).lower()
                return self.wake_word in text
            except (sr.UnknownValueError, sr.WaitTimeoutError, sr.RequestError):
                return False