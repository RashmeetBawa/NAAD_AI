class ConversationBlueprintEngine:

    def analyse(
        self,
        conversation_understanding,
        conversation_manager
    ):

        emotion = conversation_understanding.get("emotion", "Neutral")
        intent = conversation_understanding.get("intent", "Conversation")

        blueprint = {

            "engine": "Conversation Blueprint",

            "opening": "",

            "validation": "",

            "curiosity": "",

            "ending": ""

        }

        # ---------------- GREETING ----------------

        if intent == "Greeting":

            blueprint["opening"] = "Warm Greeting"
            blueprint["validation"] = ""
            blueprint["curiosity"] = "Check-in"
            blueprint["ending"] = "Stay Connected"

        # ---------------- CELEBRATION ----------------

        elif intent == "Celebration" or emotion == "Joy":

            blueprint["opening"] = "Celebrate Mood"
            blueprint["validation"] = "Celebrate Achievement"
            blueprint["curiosity"] = "Ask About Experience"
            blueprint["ending"] = "Celebrate Together"

        # ---------------- SAD ----------------

        elif emotion in ["Sad", "Negative"]:

            blueprint["opening"] = "Gentle Presence"
            blueprint["validation"] = "Validate Emotion"
            blueprint["curiosity"] = "Explore Gently"
            blueprint["ending"] = "Offer Support"

        # ---------------- FATIGUE ----------------

        elif emotion == "Fatigue":

            blueprint["opening"] = "Quiet Presence"
            blueprint["validation"] = "Acknowledge Fatigue"
            blueprint["curiosity"] = "Explore Gently"
            blueprint["ending"] = "Encourage Rest"

        # ---------------- ANGER ----------------

        elif emotion == "Anger":

            blueprint["opening"] = "Calm Presence"
            blueprint["validation"] = "Validate Emotion"
            blueprint["curiosity"] = "Understand Situation"
            blueprint["ending"] = "Stay Present"

        # ---------------- HELP ----------------

        elif intent == "Help Seeking":

            blueprint["opening"] = "Ready To Help"
            blueprint["validation"] = "Understand Question"
            blueprint["curiosity"] = "Clarify Need"
            blueprint["ending"] = "Offer Guidance"

        # ---------------- DEFAULT ----------------

        else:

            blueprint["opening"] = "Natural Start"
            blueprint["validation"] = ""
            blueprint["curiosity"] = "Learn More"
            blueprint["ending"] = "Stay Connected"

        return blueprint