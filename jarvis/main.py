import asyncio
import logging
from voice.wake_word import WakeWordDetector
from voice.speech_to_text import SpeechToText
from voice.text_to_speech import TextToSpeech
from core.brain import Brain
from core.permissions import PermissionManager
from memory.memory_store import MemoryStore
from api.server import start_api_server
from scheduler import TaskScheduler
import threading

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class JarvisAssistant:
    def __init__(self):
        self.wake_detector = WakeWordDetector(wake_word="hey jarvis")
        self.stt = SpeechToText()
        self.tts = TextToSpeech()
        self.brain = Brain()
        self.permissions = PermissionManager()
        self.memory = MemoryStore()
        self.scheduler = TaskScheduler(self.memory)

    async def listen_and_respond(self):
        """Main listening loop"""
        logger.info("Jarvis is listening...")
        while True:
            # Wait for wake word
            if await self.wake_detector.detect():
                logger.info("Wake word detected!")

                # Capture voice input
                audio = await self.stt.record_audio()
                text = await self.stt.transcribe(audio)

                if text:
                    logger.info(f"User said: {text}")

                    # Process through brain
                    response = await self.brain.process_command(text, self.permissions, self.memory)

                    # Speak response
                    await self.tts.speak(response)

                    # Store in memory
                    await self.memory.store_interaction(text, response)

    def run(self):
        """Start the assistant"""
        # Start scheduler
        self.scheduler.start()

        # Start API server in background thread
        api_thread = threading.Thread(target=start_api_server)
        api_thread.daemon = True
        api_thread.start()

        # Start main loop
        asyncio.run(self.listen_and_respond())

if __name__ == "__main__":
    jarvis = JarvisAssistant()
    jarvis.run()