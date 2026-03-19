import asyncio
import speech_recognition as sr
from pydub import AudioSegment
import io

class SpeechToText:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    async def record_audio(self, timeout=5) -> sr.AudioData:
        """Record audio from microphone"""
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
            print("Listening...")
            audio = self.recognizer.listen(source, timeout=timeout)
        return audio

    async def transcribe(self, audio: sr.AudioData) -> str:
        """Convert audio to text using Whisper"""
        try:
            # Using Google's free API for simplicity, but can be replaced with Whisper
            text = self.recognizer.recognize_google(audio)
            return text
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            return ""