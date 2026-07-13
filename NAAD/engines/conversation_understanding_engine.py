class ConversationUnderstandingEngine:

    def __init__(self):
        pass

    def analyse(self, message):

        text = message.lower().strip()

        result = {

            "engine": "Conversation Understanding",

            "intent": "Conversation",

            "emotion": "Neutral",

            "need": "Connection",

            "conversation_stage": "Opening",

            "openness": "Medium",

            "energy": "Normal",

            "risk": "Low",

            "confidence": 0.80

        }

        # ---------------- Greetings ----------------

        if text in [

            "hi",
            "hello",
            "hey",
            "good morning",
            "good evening"

        ]:

            result.update({

                "intent": "Greeting",

                "need": "Connection",

                "emotion": "Neutral",

                "conversation_stage": "Opening",

                "confidence": 0.98

            })

        # ---------------- Negative Status ----------------

        elif any(phrase in text for phrase in [
            "not good",
            "not well",
            "not ok",
            "not great",
            "not happy",
            "don't feel good",
            "do not feel good",
            "feeling bad",
            "i feel bad",
            "bad day",
            "terrible",
            "awful",
            "anxious",
            "horrible"

        ]):

            result.update({

                "intent": "Status Update",

                "emotion": "Negative",

                "need": "Comfort",

                "conversation_stage": "Opening",

                "openness": "Medium",

                "risk": "Medium",

                "confidence": 0.95

            })


        # ---------------- Positive ----------------

        elif any(word in text for word in [

            "good",
            "great",
            "happy",
            "awesome",
            "excellent"

        ]):

            result.update({

                "intent": "Status Update",

                "emotion": "Positive",

                "need": "Connection",

                "conversation_stage": "Opening",

                "openness": "High",

                "confidence": 0.96

            })

        # ---------------- Fine / Okay ----------------

        elif any(word in text for word in [

            "fine",
            "okay",
            "ok",
            "alright"

        ]):

            result.update({

                "intent": "Status Update",

                "emotion": "Neutral",

                "need": "Gentle Exploration",

                "conversation_stage": "Opening",

                "openness": "Medium",

                "confidence": 0.90

            })

        # ---------------- Tired ----------------

        elif any(word in text for word in [

            "tired",
            "exhausted",
            "burnout",
            "sleepy"

        ]):

            result.update({

                "intent": "Emotional Sharing",

                "emotion": "Fatigue",

                "need": "Support",

                "conversation_stage": "Deepening",

                "energy": "Low",

                "confidence": 0.97

            })

        # ---------------- Sad ----------------

        elif any(word in text for word in [

            "sad",
            "lonely",
            "cry",
            "hurt",
            "depressed"

        ]):

            result.update({

                "intent": "Emotional Sharing",

                "emotion": "Sad",

                "need": "Comfort",

                "conversation_stage": "Deepening",

                "risk": "Medium",

                "confidence": 0.97

            })

        # ---------------- Anger ----------------

        elif any(word in text for word in [

            "angry",
            "frustrated",
            "annoyed"

        ]):

            result.update({

                "intent": "Emotional Sharing",

                "emotion": "Anger",

                "need": "Understanding",

                "conversation_stage": "Deepening",

                "confidence": 0.95

            })

        # ---------------- Celebration ----------------

        elif any(word in text for word in [

            "selected",
            "won",
            "promotion",
            "passed",
            "success"

        ]):

            result.update({

                "intent": "Celebration",

                "emotion": "Joy",

                "need": "Celebrate",

                "conversation_stage": "Important Moment",

                "confidence": 0.99

            })

        # ---------------- Help ----------------

        elif any(word in text for word in [

            "help",
            "advice",
            "suggest",
            "guide"

        ]):

            result.update({

                "intent": "Help Seeking",

                "emotion": "Neutral",

                "need": "Guidance",

                "conversation_stage": "Problem Solving",

                "confidence": 0.96

            })

        return result