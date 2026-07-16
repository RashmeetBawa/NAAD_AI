from engines.knowledge_engine import KnowledgeEngine
from engines.response_composer import ResponseComposer
from engines.decision_engine import DecisionEngine

class CognitiveResponseEngine:

    def __init__(self):

        self.knowledge = KnowledgeEngine()

        self.composer = ResponseComposer()

        self.decision = DecisionEngine()

    def generate(

        self,
        conversation_understanding,
        blueprint,
        reasoning,
        learning,
        relationship,
        companion_personality,
        observation=None,
        understanding=None,
        companion=None,
        conversation_manager=None

    ):

        emotion = conversation_understanding.get(
            "emotion",
            "neutral"
        )

        communication_style = reasoning.get(
            "conversation_style",
            "empathetic"
        )

        response = self.knowledge.get_response(
            emotion
        )

        user_message = conversation_understanding.get("message", "")

        communication = self.knowledge.get_communication(
            communication_style
        )

        goal = blueprint.get(
            "ending",
            "support"
        ).lower().replace(" ", "_")

        reasoning_data = self.knowledge.get_reasoning(
            goal
        )
# --------------------------------------------------
# Observation Context
# --------------------------------------------------

        observation_notes = []

        if observation:

            observation_notes = observation.get(
                "observations",
                []
            )
# --------------------------------------------------
# Human Understanding
# --------------------------------------------------

        understanding_notes = []

        if understanding:

            understanding_notes = understanding.get(
                "understanding",
                []
            )

        # --------------------------------------------------
        # Companion Context
        # --------------------------------------------------

        companion_name = ""

        companion_style = ""

        if companion:

            companion_name = companion.get(
                "name",
                ""
            )

            companion_style = companion.get(
                "style",
                ""
            )

        # --------------------------------------------------
        # Conversation Goal
        # --------------------------------------------------

        conversation_goal = ""

        conversation_strategy = ""

        if conversation_manager:

            conversation_goal = conversation_manager.get(
                "goal",
                ""
            )

            conversation_strategy = conversation_manager.get(
                "strategy",
                ""
            )

        personalities = []

        traits = companion_personality.get(
            "traits",
            []
        )

        for trait in traits:

            personality = self.knowledge.get_personality(
                trait
            )

            if personality:

                personalities.append(personality)


        decision = self.decision.decide(

            responses=response,

            personalities=personalities,

            learning=learning,

            relationship=relationship,

            reasoning=reasoning_data

        )

        final_response = self.composer.compose(

            response=response,

            user_message=user_message,

            personalities=personalities,

            communication=communication,

            reasoning=reasoning_data,

            learning=learning,

            relationship=relationship,

            observation=observation_notes,

            understanding=understanding_notes,

            companion_name=companion_name,

            companion_style=companion_style,

            conversation_goal=conversation_goal,

            conversation_strategy=conversation_strategy

        )


        # final_response = self.composer.compose(

        #         response={

        #             "opening": [decision["candidate"]["opening"]],

        #             "validation": [decision["candidate"]["validation"]],

        #             "curiosity": [decision["candidate"]["curiosity"]],

        #             "ending": [decision["candidate"]["ending"]]

        #         },

        #         personalities=personalities,

        #         communication=communication,

        #         reasoning=reasoning_data,

        #         learning=learning,

        #         relationship=relationship

        #     )

        return final_response