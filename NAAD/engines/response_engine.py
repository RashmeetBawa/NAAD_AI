import random


class ResponseEngine:

    def generate(

        self,

        conversation_manager,

        conversation_understanding,

        reasoning,

        companion,

        personality

    ):

        opening = personality.get("opening", "")

        validation = personality.get("validation", "")

        curiosity = personality.get("curiosity", "")

        ending = personality.get("ending", "")

        emotion = conversation_understanding.get(
            "emotion",
            "Neutral"
        )

        response = []

        # ---------------- OPENING ----------------

        if opening:

            response.append(opening)

        # ---------------- VALIDATION ----------------

        if validation:

            response.append(validation)

        # ---------------- EMOTION ----------------

        if emotion == "Positive":

            response.append(

                random.choice([

                    "I'm really happy things are going well.",

                    "Let's enjoy this moment together.",

                    "Moments like these deserve to be celebrated."

                ])

            )

        elif emotion == "Sad":

            response.append(

                random.choice([

                    "You don't have to carry this alone.",

                    "It's okay to feel this way.",

                    "I'm here with you."

                ])

            )

        elif emotion == "Anger":

            response.append(

                random.choice([

                    "Your feelings are valid.",

                    "Let's understand what happened.",

                    "I'm listening."

                ])

            )

        elif emotion == "Fatigue":

            response.append(

                random.choice([

                    "You sound exhausted today.",

                    "Let's take things slowly.",

                    "You deserve some rest."

                ])

            )

        # ---------------- CURIOSITY ----------------

        if curiosity:

            response.append(curiosity)

        # ---------------- ENDING ----------------

        if ending:

            response.append(ending)

        return "\n\n".join(response)