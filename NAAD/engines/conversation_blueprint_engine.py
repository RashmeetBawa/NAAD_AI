class ConversationBlueprintEngine:

    def analyse(
        self,
        conversation_understanding,
        conversation_manager
    ):

        intent = conversation_understanding.get("intent")
        goal = conversation_manager.get("goal")

        blueprint = {

            "engine": "Conversation Blueprint",

            "opening": "",

            "validation": "",

            "curiosity": "",

            "ending": ""

        }

        # ---------------- Greeting ----------------

        if intent == "Greeting":

            blueprint["opening"] = "Warm Greeting"
            blueprint["curiosity"] = "Check-in"

        # ---------------- Positive ----------------

        elif goal == "Build Connection":

            blueprint["opening"] = "Celebrate Mood"
            blueprint["validation"] = "Acknowledge Positive Emotion"
            blueprint["curiosity"] = "Ask About Experience"
            blueprint["ending"] = "Keep Conversation Going"

        # ---------------- Support ----------------

        elif goal == "Provide Support":

            blueprint["opening"] = "Gentle Presence"
            blueprint["validation"] = "Validate Emotion"
            blueprint["curiosity"] = "Explore Gently"
            blueprint["ending"] = "Offer Support"

        # ---------------- Help ----------------

        elif goal == "Answer":

            blueprint["opening"] = "Ready To Help"
            blueprint["validation"] = "Understand Question"
            blueprint["ending"] = "Invite More"

        # ---------------- Explore ----------------

        else:

            blueprint["opening"] = "Natural Start"
            blueprint["curiosity"] = "Learn More"
            blueprint["ending"] = "Stay Connected"

        return blueprint