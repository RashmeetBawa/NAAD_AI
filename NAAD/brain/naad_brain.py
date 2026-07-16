from engines.voice_engine import VoiceEngine
from engines.vision_engine import VisionEngine
from engines.behaviour_engine import BehaviourEngine
from engines.memory_engine import MemoryEngine
from engines.baseline_engine import BaselineEngine
from engines.observation_engine_v2 import ObservationEngine
from engines.understanding_engine import UnderstandingEngine
from engines.reasoning_engine import ReasoningEngine
from engines.companion_engine import CompanionEngine
from engines.learning_engine import LearningEngine
#from engines.response_engine import ResponseEngine
from engines.cognitive_response_engine import CognitiveResponseEngine
from engines.relationship_engine import RelationshipEngine
from engines.conversation_engine import ConversationEngine
from engines.conversation_understanding_engine import ConversationUnderstandingEngine
from engines.human_model_engine import HumanModelEngine
from engines.conversation_manager_engine import ConversationManagerEngine
from engines.conversation_blueprint_engine import ConversationBlueprintEngine
from engines.companion_personality_engine import CompanionPersonalityEngine
from engines.voice_response_engine import VoiceResponseEngine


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
        self.learning = LearningEngine()
        #self.response = ResponseEngine()
        self.response = CognitiveResponseEngine()
        self.relationship = RelationshipEngine()
        self.conversation = ConversationEngine()
        self.conversation_understanding = ConversationUnderstandingEngine()
        self.conversation_manager = ConversationManagerEngine()
        self.blueprint = ConversationBlueprintEngine()
        self.companion_personality = CompanionPersonalityEngine()
        self.human = HumanModelEngine()
        self.voice_response = VoiceResponseEngine()

        print("NAAD Brain Ready!")

    def run(self):

        print("\n------ CONVERSATION ------")

        # Ask for name only once
        # self.human.ensure_profile()

        # human = self.human.get_model()

        # welcome = self.conversation.start(
        #     human
        # )

        self.human.ensure_profile()

        human = self.human.get_model()


        if len(self.conversation.get_history())==0:

            welcome = self.conversation.start(

                human

            )


            self.voice_response.speak(

                text=welcome,

                emotion="Neutral",

                conversation_style="Warm",

                priority="Normal"

            )

        else:

            welcome=""

        # print("NAAD:", welcome)

        self.voice_response.speak(
            text=welcome,
            emotion="Neutral",
            conversation_style="Warm",
            priority="Normal"
        )

        while True:

            user_message = input("\nYou : ")

            if user_message.lower() in [
                "bye",
                "exit",
                "quit"
            ]:
                print("NAAD: Take care! I'm always here.")
                break

            self.conversation.receive(user_message)
        # print("\n------ CONVERSATION ------")

        # welcome = self.conversation.start(
        #     self.human.get_model()
        # )

        # print("NAAD:", welcome)

        # user_message = input("\nYou : ")

        #self.conversation.receive(user_message)

            print("\n------ CONVERSATION UNDERSTANDING ------")

            conversation_understanding = (
                self.conversation_understanding.analyse(
                    user_message
                )
            )

            print(conversation_understanding)

            print("\n------ VOICE ------")

            audio = self.voice.listen()

            voice = self.voice.analyse(audio)

            print(voice)

            print("\n------ VISION ------")

            vision = self.vision.analyse()

            print(vision)

            self.human.update_voice(voice)

            print("\n------ BEHAVIOUR ------")

            behaviour = self.behaviour.analyse()

            print(behaviour)

            self.human.update_behaviour(behaviour)

            print("\n------ MEMORY ------")

            memory = self.memory.analyse()

            print(memory)

            self.human.update_memory(memory)

            print("\n------ HUMAN MODEL ------")

            human = self.human.get_model()

            print(human)

            print("\n------ BASELINE ------")

            baseline = self.baseline.analyse(human)

            print(baseline)

            print("\n------ OBSERVATION ------")

            observation = self.observation.analyse(
                human,
                baseline,
                vision
            )

            print(observation)

            print("\n------ UNDERSTANDING ------")

            understanding = self.understanding.analyse(
                observation,
                human
            )

            self.human.update_state(
                conversation_understanding
            )

            self.human.update_context(
                conversation_understanding
            )

            # self.human.model["human_state"] = {

            #     "emotion": conversation_understanding["emotion"],

            #     "energy": conversation_understanding["energy"],

            #     "need": conversation_understanding["need"],

            #     "topic": conversation_understanding["topic"],

            #     "risk": conversation_understanding["risk"]

            # }

            print(understanding)

            print("\n------ REASONING ------")

            # reasoning = self.reasoning.analyse(
            #     understanding,
            #     human
            # )

            reasoning = self.reasoning.analyse(
                conversation_understanding,
                understanding,
                human
            )

            print(reasoning)

            print("\n------ COMPANION ------")

            companion = self.companion.analyse(
                reasoning,
                human,
                conversation_understanding
            )

            print(companion)

            print("\n------ LEARNING ------")

            learning = self.learning.analyse(
                conversation_understanding,
                observation,
                relationship if "relationship" in locals() else {},
                human
            )

            print(learning)


            print("\n------ RELATIONSHIP ------")

            relationship = self.relationship.update_after_conversation(
                conversation_understanding,
                learning
            )

            print(relationship)

            learning = self.learning.analyse(

                conversation_understanding,

                observation,

                relationship,

                human

            )

            print(learning)

            print(learning)

            print("\n------ CONVERSATION MANAGER ------")

            conversation_manager = self.conversation_manager.analyse(
                conversation_understanding,
                relationship,
                understanding
            )

            print(conversation_manager)

            print("\n------ CONVERSATION BLUEPRINT ------")

            blueprint = self.blueprint.analyse(
                conversation_understanding,
                conversation_manager
            )

            print(blueprint)

            print("\n------ COMPANION PERSONALITY ------")

            companion_personality = self.companion_personality.analyse(
                blueprint,
                human["companion_model"]
            )

            print(companion_personality)

            print("\n------ RESPONSE ------")

            # response = self.response.generate(
            #     conversation_manager,
            #     conversation_understanding,
            #     reasoning,
            #     companion,
            #     companion_personality
            # )

            response = self.response.generate(

                conversation_understanding=conversation_understanding,
                blueprint=blueprint,
                reasoning=reasoning,
                learning=learning,
                relationship=relationship,
                understanding=understanding,
                observation=observation,
                companion=companion,
                conversation_manager=conversation_manager,
                companion_personality=human["companion_model"]
                
            )

            print(response)

            reply = self.conversation.respond(
                {
                    "response": response
                }
            )

            self.memory.save_conversation(

                user=user_message,

                naad=reply,

                emotion=conversation_understanding["emotion"],

                topic=conversation_understanding["topic"]

            )

            print("\n------ FINAL RESPONSE ------")

            print("NAAD:", reply)

            self.voice_response.speak(

                text=reply,

                emotion=conversation_understanding["emotion"],

                conversation_style=reasoning["conversation_style"],

                priority=reasoning["priority"]

            )

        return {
            "conversation_understanding": conversation_understanding,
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
            "learning": learning,
            "relationship": relationship,
            "response": response,
            "conversation": self.conversation.get_history()
        }
    
    def process(self, user_message):

        self.human.ensure_profile()

        human = self.human.get_model()

        if len(self.conversation.get_history()) == 0:

            welcome = self.conversation.start(human)

            self.voice_response.speak(

                text=welcome,

                emotion="Neutral",

                conversation_style="Warm",

                priority="Normal"

            )

        print("\n------ CONVERSATION ------")

        self.human.ensure_profile()

        self.conversation.receive(user_message)

        print("\n------ CONVERSATION UNDERSTANDING ------")

        conversation_understanding = (
            self.conversation_understanding.analyse(
                user_message
            )
        )

        print(conversation_understanding)

        print("\n------ VOICE ------")

        audio = self.voice.listen()

        voice = self.voice.analyse(audio)

        print(voice)

        print("\n------ VISION ------")

        vision = self.vision.analyse()

        print(vision)

        self.human.update_voice(voice)

        print("\n------ BEHAVIOUR ------")

        behaviour = self.behaviour.analyse()

        print(behaviour)

        self.human.update_behaviour(behaviour)

        print("\n------ MEMORY ------")

        memory = self.memory.analyse()

        print(memory)

        self.human.update_memory(memory)

        print("\n------ HUMAN MODEL ------")

        human = self.human.get_model()

        print(human)

        print("\n------ BASELINE ------")

        baseline = self.baseline.analyse(human)

        print(baseline)

        print("\n------ OBSERVATION ------")

        observation = self.observation.analyse(

            human,
            baseline,
            vision

        )

        print(observation)

        print("\n------ UNDERSTANDING ------")

        understanding = self.understanding.analyse(

            observation,
            human

        )

        self.human.update_state(

            conversation_understanding

        )

        self.human.update_context(

            conversation_understanding

        )

        print(understanding)

        print("\n------ REASONING ------")

        reasoning = self.reasoning.analyse(

            conversation_understanding,
            understanding,
            human

        )

        print(reasoning)

        print("\n------ COMPANION ------")

        companion = self.companion.analyse(

            reasoning,
            human,
            conversation_understanding

        )

        print(companion)

        print("\n------ LEARNING ------")

        learning = self.learning.analyse(

            conversation_understanding,
            observation,
            {},
            human

        )

        print(learning)

        print("\n------ RELATIONSHIP ------")

        relationship = self.relationship.update_after_conversation(

            conversation_understanding,
            learning

        )

        print(relationship)

        learning = self.learning.analyse(

            conversation_understanding,
            observation,
            relationship,
            human

        )

        print("\n------ CONVERSATION MANAGER ------")

        conversation_manager = (

            self.conversation_manager.analyse(

                conversation_understanding,
                relationship,
                understanding

            )
        )

        print(conversation_manager)

        print("\n------ CONVERSATION BLUEPRINT ------")

        blueprint = self.blueprint.analyse(

            conversation_understanding,
            conversation_manager

        )

        print(blueprint)

        print("\n------ COMPANION PERSONALITY ------")

        companion_personality = (

            self.companion_personality.analyse(

                blueprint,
                human["companion_model"]

            )
        )

        print(companion_personality)

        print("\n------ RESPONSE ------")

        response = self.response.generate(

            conversation_understanding=conversation_understanding,

            blueprint=blueprint,

            reasoning=reasoning,

            learning=learning,

            relationship=relationship,

            understanding=understanding,

            observation=observation,

            companion=companion,

            conversation_manager=conversation_manager,

            companion_personality=human["companion_model"]

        )

        print(response)

        reply = self.conversation.respond(

            {

                "response": response

            }

        )

        self.memory.save_conversation(

            user=user_message,

            naad=reply,

            emotion=conversation_understanding["emotion"],

            topic=conversation_understanding["topic"]

        )

        print("\n------ FINAL RESPONSE ------")

        print("NAAD :", reply)

        self.voice_response.speak(

            text=reply,

            emotion=conversation_understanding["emotion"],

            conversation_style=reasoning["conversation_style"],

            priority=reasoning["priority"]

        )

        return {

            "reply": reply,

            "conversation_understanding":
            conversation_understanding,

            "voice": voice,

            "vision": vision,

            "welcome":welcome if "welcome" in locals() else "",

            "behaviour": behaviour,

            "memory": memory,

            "human": human,

            "baseline": baseline,

            "observation": observation,

            "understanding": understanding,

            "reasoning": reasoning,

            "companion": companion,

            "learning": learning,

            "relationship": relationship,

            "response": response,

            "conversation":
            self.conversation.get_history()

        }

    # def process(self,user_message):

    #   conversation_understanding=(

    #         self.conversation_understanding.analyse(

    #               user_message

    #         )

    #   )


    #   return{

    #         "conversation_understanding":

    #         conversation_understanding

    #   }