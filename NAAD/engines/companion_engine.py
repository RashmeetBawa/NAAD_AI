class CompanionEngine:

    def __init__(self):
        pass

    def analyse(self, reasoning, human_model):

        companion = human_model.get("companion_model", {})

        companion_name = companion.get("name", "Buddy")
        companion_type = companion.get("type", "Friend")

        style = reasoning["conversation_style"]

        # ----------------------------

        if companion_type == "Family Member":

            if style == "Calm":

                response = (
                    "I'm here with you. "
                    "You don't have to explain everything. "
                    "Take your time."
                )

            elif style == "Warm":

                response = (
                    "You've been quiet today. "
                    "I'm listening whenever you're ready."
                )

            else:

                response = (
                    "How has your day been?"
                )

        # ----------------------------

        elif companion_type == "Friend":

            if style == "Calm":

                response = (
                    "Hey... no pressure today. "
                    "Let's just talk."
                )

            elif style == "Warm":

                response = (
                    "You seem quieter than usual. "
                    "Want to tell me what's going on?"
                )

            else:

                response = (
                    "What's happening today?"
                )

        # ----------------------------

        else:

            response = (
                "I'm here."
            )

        return {

            "engine": "Companion",

            "name": companion_name,

            "type": companion_type,

            "style": style,

            "response": response

        }