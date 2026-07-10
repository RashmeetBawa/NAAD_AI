class ResponseEngine:

    def generate(self, reasoning, companion):

        priority = reasoning.get("priority", "Medium")

        style = reasoning.get("conversation_style", "Warm")

        reply = companion.get("response", "")

        if priority == "High":

            return (
                f"{reply}\n\n"
                "Take your time. I'm here with you."
            )

        elif style == "Warm":

            return (
                f"{reply}\n\n"
                "You don't have to explain everything immediately."
            )

        else:

            return reply