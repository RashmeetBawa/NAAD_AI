from engines.voice_engine import VoiceEngine
from engines.vision_engine import VisionEngine
from engines.behaviour_engine import BehaviourEngine
from engines.memory_engine import MemoryEngine
from engines.baseline_engine import BaselineEngine
from engines.observation_engine_v2 import ObservationEngine
from engines.understanding_engine import UnderstandingEngine
from engines.reasoning_engine import ReasoningEngine
from engines.companion_engine import CompanionEngine
from engines.response_engine import ResponseEngine
from engines.conversation_engine import ConversationEngine
from engines.human_model_engine import HumanModelEngine


class NAADBrain:

    def __init__(self):

        print("Initializing NAAD Brain...")

        self.voice = VoiceEngine()
        self.vision = VisionEngine()
        self.behaviour = BehaviourEngine()
        self.memory = MemoryEngine()
        self.baseline = BaselineEngine()
        self.observation = ObservationEngine()
        self.understanding = UnderstandingEngine()
        self.reasoning = ReasoningEngine()
        self.companion = CompanionEngine()
        self.response = ResponseEngine()
        self.conversation = ConversationEngine()
        self.human = HumanModelEngine()

        print("NAAD Brain Ready!")

    def run(self):

        print("\n------ CONVERSATION ------")

        welcome = self.conversation.start(
            self.human.get_model()
        )

        print("NAAD:", welcome)

        user_message = input("\nYou : ")

        self.conversation.receive(user_message)

        print("\n------ VOICE ------")

        audio = self.voice.listen()

        voice = self.voice.analyse(audio)

        print(voice)

        print("\n------ VISION ------")

        vision = self.vision.analyse()

        print(vision)

        self.human.update_voice(voice)

        # ---------------- BEHAVIOUR ----------------

        print("\n------ BEHAVIOUR ------")

        behaviour = self.behaviour.analyse()

        print(behaviour)

        self.human.update_behaviour(behaviour)

        # ---------------- MEMORY ----------------

        print("\n------ MEMORY ------")

        memory = self.memory.analyse()

        print(memory)

        self.human.update_memory(memory)

        # ---------------- HUMAN MODEL ----------------

        print("\n------ HUMAN MODEL ------")

        human = self.human.get_model()

        print(human)

        # ---------------- BASELINE ----------------

        print("\n------ BASELINE ------")

        baseline = self.baseline.analyse(human)

        print(baseline)

        # ---------------- OBSERVATION ----------------

        print("\n------ OBSERVATION ------")

        observation = self.observation.analyse(
            human,
            baseline,
            vision
        )

        print(observation)

        # ---------------- UNDERSTANDING ----------------

        print("\n------ UNDERSTANDING ------")

        understanding = self.understanding.analyse(
            observation,
            human
        )

        print(understanding)

        # ---------------- REASONING ----------------

        print("\n------ REASONING ------")

        reasoning = self.reasoning.analyse(
            understanding,
            human
        )

        print(reasoning)

        print("\n------ COMPANION ------")

        companion = self.companion.analyse(
             reasoning,
             human
         )
        
        print(companion)

        print("\n------ RESPONSE ------")

        response = self.response.generate(
            reasoning,
            companion
        )

        print(response)

        reply = self.conversation.respond(
            {
                "response": response
            }
        )

        print("\n------ FINAL RESPONSE ------")
        print("NAAD:", reply)

        # ---------------- RETURN ----------------

        return {
            "voice": voice,
            "vision": vision,
            "behaviour": behaviour,
            "memory": memory,
            "human": human,
            "baseline": baseline,
            "observation": observation,
            "understanding": understanding,
            "reasoning": reasoning,
            "companion": companion,
            "response": response,
            "conversation": self.conversation.get_history()
        }