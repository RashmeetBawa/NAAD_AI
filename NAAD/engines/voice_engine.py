import sounddevice as sd
import numpy as np


class VoiceEngine:

    def __init__(self):
        self.sample_rate = 44100
        self.duration = 5  # seconds

    def listen(self):

        print("🎙 Listening for 5 seconds...")

        recording = sd.rec(
            int(self.duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32"
        )

        sd.wait()

        print("✅ Recording Complete")

        audio = recording.flatten()

        return audio

    def analyse(self, audio):

        volume = float(np.mean(np.abs(audio)))

        peak = float(np.max(np.abs(audio)))

        silence = np.sum(np.abs(audio) < 0.01)

        silence_ratio = silence / len(audio)

        if volume < 0.02:
            energy = "Low"

        elif volume < 0.05:
            energy = "Moderate"

        else:
            energy = "High"

        return {

            "average_volume": round(volume,4),

            "peak_volume": round(peak,4),

            "energy": energy,

            "silence_ratio": round(silence_ratio,2)

        }