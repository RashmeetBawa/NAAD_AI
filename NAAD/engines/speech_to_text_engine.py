import speech_recognition as sr
import tempfile
import soundfile as sf


class SpeechToTextEngine:

    def transcribe(self, audio, sample_rate=44100):

        # Save temporary wav file
        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as f:

            sf.write(f.name, audio, sample_rate)

            recognizer = sr.Recognizer()

            with sr.AudioFile(f.name) as source:

                data = recognizer.record(source)

        try:

            text = recognizer.recognize_google(data)

        except Exception:

            text = ""

        return text