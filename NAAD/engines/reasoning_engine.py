class ReasoningEngine:

    def __init__(self):
        pass

    def analyse(self, understanding, human_model):

        thoughts = understanding["understanding"]

        companion = human_model.get(
            "companion_model",
            {}
        )

        reasoning = []

        conversation_style = "Normal"

        priority = "Normal"

        # ------------------------------

        if "The user appears mentally fatigued." in thoughts:

            reasoning.append(
                "Speak slowly and don't overwhelm the user."
            )

            conversation_style = "Calm"

            priority = "High"

        # ------------------------------

        if "The user seems socially withdrawn today." in thoughts:

            reasoning.append(
                "Encourage conversation naturally without pressure."
            )

            conversation_style = "Warm"

        # ------------------------------

        if len(reasoning) == 0:

            reasoning.append(
                "Continue normal conversation."
            )

        return {

            "engine": "Reasoning",

            "priority": priority,

            "conversation_style": conversation_style,

            "companion": companion,

            "reasoning": reasoning

        }