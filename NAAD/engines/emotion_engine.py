from engines.voice_engine import VoiceEngine
from engines.behaviour_engine import BehaviourEngine


class EmotionEngine:

    def __init__(self):

        self.voice = VoiceEngine()
        self.behaviour = BehaviourEngine()

    def analyse(self):

        # -------------------------
        # Voice
        # -------------------------

        audio = self.voice.listen()

        voice = self.voice.analyse(audio)

        # -------------------------
        # Behaviour
        # -------------------------

        behaviour = self.behaviour.analyse()

        evidence = []

        score = 0

        # Voice

        if voice["energy"] == "Low":

            evidence.append("Low vocal energy")
            score += 1

        if voice["silence_ratio"] > 0.8:

            evidence.append("Long pauses while speaking")
            score += 1

        # Behaviour

        if behaviour["metrics"]["average_message_length"] < 20:

            evidence.append("Short responses")
            score += 1

        # -------------------------

        if score == 0:

            emotion = "Neutral"

        elif score == 1:

            emotion = "Slightly Low"

        elif score == 2:

            emotion = "Low Mood"

        else:

            emotion = "Needs Attention"

        return {

            "engine": "Emotion",

            "emotion": emotion,

            "confidence": round(0.70 + score * 0.08, 2),

            "voice": voice,

            "behaviour": behaviour,

            "evidence": evidence

        }