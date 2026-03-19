import asyncio
from voice.text_to_speech import TextToSpeech
from voice.speech_to_text import SpeechToText

class PermissionManager:
    def __init__(self):
        self.tts = TextToSpeech()
        self.stt = SpeechToText()

    async def request_approval(self, action: str) -> bool:
        """Request user approval for an action"""
        await self.tts.speak(f"I need permission to {action}. Say 'yes' to approve or 'no' to deny.")

        # Listen for response
        audio = await self.stt.record_audio(timeout=10)
        response = await self.stt.transcribe(audio)

        if response and "yes" in response.lower():
            await self.tts.speak("Permission granted.")
            return True
        else:
            await self.tts.speak("Permission denied.")
            return False