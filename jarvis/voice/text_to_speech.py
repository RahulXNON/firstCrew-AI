import asyncio
import pyttsx3
from TTS.api import TTS

class TextToSpeech:
    def __init__(self):
        # Try Coqui TTS first, fallback to pyttsx3
        try:
            self.tts = TTS("tts_models/en/ljspeech/tacotron2-DDC_ph")
            self.use_coqui = True
        except:
            self.tts = pyttsx3.init()
            self.use_coqui = False

    async def speak(self, text: str):
        """Convert text to speech"""
        if self.use_coqui:
            self.tts.tts_to_file(text=text, file_path="temp_audio.wav")
            # Play the audio file (would need pygame or similar)
            print(f"Speaking: {text}")
        else:
            self.tts.say(text)
            self.tts.runAndWait()