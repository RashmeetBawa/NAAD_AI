class ConversationManagerEngine:

    def analyse(
        self,
        conversation,
        relationship,
        understanding
    ):

        emotion = conversation.get("emotion", "Neutral")
        intent = conversation.get("intent", "Conversation")

        trust = relationship.get("trust", 50)

        if emotion == "Positive":

            goal = "Build Connection"

        elif emotion == "Negative":

            goal = "Provide Support"

        elif intent == "Question":

            goal = "Answer"

        else:

            goal = "Explore"

        if trust < 60:

            strategy = "Ask simple open questions."

        elif trust < 80:

            strategy = "Show curiosity."

        else:

            strategy = "Talk naturally like a close companion."

        return {

            "engine": "Conversation Manager",

            "goal": goal,

            "strategy": strategy

        }