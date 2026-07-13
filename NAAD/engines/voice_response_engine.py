import io
import os

import sounddevice as sd
import soundfile as sf

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()


class VoiceResponseEngine:

    def __init__(self):

        self.client = ElevenLabs(
            api_key=os.getenv("ELEVEN_API_KEY")
        )

        # Default Voice
        self.voice_id = "EXAVITQu4vr4xnSDxMaL"      # Rachel
        self.model_id = "eleven_multilingual_v2"

        print("Voice Response Engine Ready!")

    # --------------------------------------------------
    # Decide how the voice should sound
    # --------------------------------------------------

    def _get_voice_settings(
        self,
        emotion,
        conversation_style,
        priority
    ):

        settings = {

            "stability": 0.60,
            "similarity": 0.90,
            "style": 0.30

        }

        if emotion == "Sad":

            settings["stability"] = 0.85
            settings["style"] = 0.15

        elif emotion == "Joy":

            settings["stability"] = 0.45
            settings["style"] = 0.80

        elif emotion == "Anger":

            settings["stability"] = 0.70
            settings["style"] = 0.55

        if priority == "High":

            settings["stability"] += 0.10

        return settings

    # --------------------------------------------------
    # Generate audio using ElevenLabs
    # --------------------------------------------------

    def _generate_audio(self, text):

        return self.client.text_to_speech.convert(

            voice_id=self.voice_id,

            model_id=self.model_id,

            text=text

        )

    # --------------------------------------------------
    # Play generated audio
    # --------------------------------------------------

    def _play_audio(self, audio):

        audio_bytes = b"".join(audio)

        data, sample_rate = sf.read(

            io.BytesIO(audio_bytes)

        )

        sd.play(data, sample_rate)

        sd.wait()

    # --------------------------------------------------
    # Public function
    # --------------------------------------------------

    def speak(

        self,

        text,

        emotion="Neutral",

        conversation_style="Warm",

        priority="Medium"

    ):

        print("🔊 Speaking...")

        settings = self._get_voice_settings(

            emotion,

            conversation_style,

            priority

        )

        print("Voice Settings:", settings)

        audio = self._generate_audio(text)

        self._play_audio(audio)

        print("✅ Finished Speaking")