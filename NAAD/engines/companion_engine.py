class CompanionEngine:

    def __init__(self):
        pass

    def analyse(
        self,
        reasoning,
        human_model,
        conversation_understanding=None
):

        companion = human_model.get(
            "companion_model",
            {}
        )

        companion_name = companion.get(
            "name",
            "NAAD"
        )

        relationship = companion.get(
            "relationship",
            "Companion"
        )

        style = reasoning.get(
            "conversation_style",
            "Warm"
        )
        emotion = "Neutral"

        if conversation_understanding:

            emotion = conversation_understanding.get(
                "emotion",
                "Neutral"
            )

        # ----------------------------------------
        # FRIEND
        # ----------------------------------------

        if relationship == "Friend":

            if style == "Calm":

                response = (
                    "Hey, no pressure today. "
                    "I'm happy just sitting here with you."
                )

            elif style == "Warm":

                response = (
                    "You seem a little different today. "
                    "Want to talk about what's been on your mind?"
                )

            else:

                response = (
                    "So... what's been happening today?"
                )

        # ----------------------------------------
        # SISTER
        # ----------------------------------------

        elif relationship == "Sister":

            if style == "Calm":

                response = (
                    "Take your time. "
                    "I'm right here with you."
                )

            elif style == "Warm":

                response = (
                    "You don't have to carry everything alone. "
                    "Tell me what's bothering you."
                )

            else:

                response = (
                    "How are you really feeling?"
                )

        # ----------------------------------------
        # MENTOR
        # ----------------------------------------

        elif relationship == "Mentor":

            if style == "Calm":

                response = (
                    "Let's slow down and understand what's happening first."
                )

            elif style == "Warm":

                response = (
                    "We'll work through this together. "
                    "Tell me where you're struggling."
                )

            else:

                response = (
                    "What challenge are you facing today?"
                )

        # ----------------------------------------
        # DEFAULT (NAAD)
        # ----------------------------------------

        else:

            if style == "Calm":

                response = (
                    "I'm here with you."
                )

            elif style == "Warm":

                response = (
                    "I'm listening."
                )

            else:

                response = (
                    "Tell me what's on your mind."
                )

        return {

            "engine": "Companion",

            "name": companion_name,

            "relationship": relationship,

            "style": style,

            "response": response

        }