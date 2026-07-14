import sounddevice as sd
import numpy as np


class VoiceRecorderEngine:

    def __init__(self):

        self.sample_rate = 44100

        self.recording = None

        self.stream = None

        self.frames = []


    def _callback(self, indata, frames, time, status):

        self.frames.append(indata.copy())


    def start(self):

        self.frames = []

        print("🎙 Recording...")

        self.stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            callback=self._callback
        )

        self.stream.start()


    def stop(self):

        if self.stream is not None:

            self.stream.stop()

            self.stream.close()

        print("✅ Recording Finished")

        audio = np.concatenate(self.frames, axis=0)

        return audio.flatten()