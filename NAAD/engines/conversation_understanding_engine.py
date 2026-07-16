class ConversationUnderstandingEngine:

    def __init__(self):
        pass

    # -------------------------------------------------------

    def analyse(self, message):

        text = message.lower()

        result = {

            "engine": "Conversation Understanding",

            "intent": "Conversation",

            "message": message,

            "emotion": "Neutral",

            "need": "Connection",

            "topic": "General",

            "conversation_stage": "Opening",

            "openness": "Medium",

            "energy": "Normal",

            "risk": "Low",

            "confidence": 0.90

        }

        # =====================================================
        # TOPIC DETECTION
        # =====================================================

        topics = {

            "Studies": [

                "study","studies","college","exam","assignment",

                "cgpa","grades","class","semester","iit","mba",

                "placement","internship","course"

            ],

            "Career":[

                "job","career","office","boss","work",

                "promotion","interview","company"

            ],

            "Family":[

                "mom","mother","dad","father",

                "parents","brother","sister","family"

            ],

            "Relationship":[

                "girlfriend","boyfriend","relationship",

                "partner","love","breakup"

            ],

            "Health":[

                "health","doctor","pain","hospital",

                "medicine","sick","ill","fever"

            ],

            "Mental Health":[

                "anxiety","panic","depressed",

                "stress","lonely","alone",

                "overthinking","worthless"

            ],

            "Finance":[

                "money","salary","loan",

                "debt","rent","expense"

            ]

        }

        for topic, words in topics.items():

            if any(word in text for word in words):

                result["topic"] = topic

                break

        # =====================================================
        # EMOTION
        # =====================================================

        if any(word in text for word in [

            "sad","cry","hurt","bad day",

            "upset","heartbroken"

        ]):

            result["emotion"] = "Sad"

        elif any(word in text for word in [

            "angry","mad","furious",

            "annoyed","hate"

        ]):

            result["emotion"] = "Anger"

        elif any(word in text for word in [

            "happy","great","awesome",

            "excited","won"

        ]):

            result["emotion"] = "Joy"

        elif any(word in text for word in [

            "sleepy","tired","fatigue",

            "exhausted","drained"

        ]):

            result["emotion"] = "Fatigue"

            result["energy"] = "Low"

        elif any(word in text for word in [

            "stress","anxiety","anxious",

            "panic","worried","scared"

        ]):

            result["emotion"] = "Anxiety"

        # =====================================================
        # INTENT
        # =====================================================

        if any(word in text for word in [

            "help","suggest","advice",

            "what should i do","guide me"

        ]):

            result["intent"] = "Help Seeking"

            result["need"] = "Guidance"

        elif any(word in text for word in [

            "hello","hi","hey"

        ]):

            result["intent"] = "Greeting"

        elif any(word in text for word in [

            "thank you","thanks"

        ]):

            result["intent"] = "Gratitude"

        elif any(word in text for word in [

            "i feel","i am","i'm","today"

        ]):

            result["intent"] = "Emotional Sharing"

            result["need"] = "Support"

        # =====================================================
        # STUDY STRESS
        # =====================================================

        if result["topic"] == "Studies":

            if any(word in text for word in [

                "can't",

                "struggling",

                "fail",

                "pressure",

                "overwhelmed"

            ]):

                result["emotion"] = "Anxiety"

                result["intent"] = "Help Seeking"

                result["need"] = "Guidance"

        # =====================================================
        # RELATIONSHIP
        # =====================================================

        if result["topic"] == "Relationship":

            result["need"] = "Comfort"

        # =====================================================
        # FAMILY
        # =====================================================

        if result["topic"] == "Family":

            result["need"] = "Support"

        # =====================================================
        # RISK
        # =====================================================

        if any(word in text for word in [

            "die",

            "suicide",

            "kill myself",

            "end my life"

        ]):

            result["risk"] = "High"

        elif any(word in text for word in [

            "hopeless",

            "worthless"

        ]):

            result["risk"] = "Medium"

        # =====================================================
        # STAGE
        # =====================================================

        if result["intent"] == "Help Seeking":

            result["conversation_stage"] = "Problem Solving"

        elif result["intent"] == "Emotional Sharing":

            result["conversation_stage"] = "Deepening"

        return result


# class ConversationUnderstandingEngine:

#     def __init__(self):
#         pass

#     def analyse(self, message):

#         text = message.lower().strip()

#         result = {

#             "engine": "Conversation Understanding",

#             "intent": "Conversation",

#             "emotion": "Neutral",

#             "need": "Connection",

#             "conversation_stage": "Opening",

#             "openness": "Medium",

#             "energy": "Normal",

#             "risk": "Low",

#             "confidence": 0.80

#         }

#         # ---------------- Greetings ----------------

#         if text in [

#             "hi",
#             "hello",
#             "hey",
#             "good morning",
#             "good evening"

#         ]:

#             result.update({

#                 "intent": "Greeting",

#                 "need": "Connection",

#                 "emotion": "Neutral",

#                 "conversation_stage": "Opening",

#                 "confidence": 0.98

#             })

#         # ---------------- Negative Status ----------------

#         elif any(phrase in text for phrase in [
#             "not good",
#             "not well",
#             "not ok",
#             "not great",
#             "not happy",
#             "don't feel good",
#             "do not feel good",
#             "feeling bad",
#             "i feel bad",
#             "bad day",
#             "terrible",
#             "awful",
#             "anxious",
#             "horrible"

#         ]):

#             result.update({

#                 "intent": "Status Update",

#                 "emotion": "Negative",

#                 "need": "Comfort",

#                 "conversation_stage": "Opening",

#                 "openness": "Medium",

#                 "risk": "Medium",

#                 "confidence": 0.95

#             })


#         # ---------------- Positive ----------------

#         elif any(word in text for word in [

#             "good",
#             "great",
#             "happy",
#             "awesome",
#             "excellent"

#         ]):

#             result.update({

#                 "intent": "Status Update",

#                 "emotion": "Positive",

#                 "need": "Connection",

#                 "conversation_stage": "Opening",

#                 "openness": "High",

#                 "confidence": 0.96

#             })

#         # ---------------- Fine / Okay ----------------

#         elif any(word in text for word in [

#             "fine",
#             "okay",
#             "ok",
#             "alright"

#         ]):

#             result.update({

#                 "intent": "Status Update",

#                 "emotion": "Neutral",

#                 "need": "Gentle Exploration",

#                 "conversation_stage": "Opening",

#                 "openness": "Medium",

#                 "confidence": 0.90

#             })

#         # ---------------- Tired ----------------

#         elif any(word in text for word in [

#             "tired",
#             "exhausted",
#             "burnout",
#             "sleepy"

#         ]):

#             result.update({

#                 "intent": "Emotional Sharing",

#                 "emotion": "Fatigue",

#                 "need": "Support",

#                 "conversation_stage": "Deepening",

#                 "energy": "Low",

#                 "confidence": 0.97

#             })

#         # ---------------- Sad ----------------

#         elif any(word in text for word in [

#             "sad",
#             "lonely",
#             "cry",
#             "hurt",
#             "depressed"

#         ]):

#             result.update({

#                 "intent": "Emotional Sharing",

#                 "emotion": "Sad",

#                 "need": "Comfort",

#                 "conversation_stage": "Deepening",

#                 "risk": "Medium",

#                 "confidence": 0.97

#             })

#         # ---------------- Anger ----------------

#         elif any(word in text for word in [

#             "angry",
#             "frustrated",
#             "annoyed"

#         ]):

#             result.update({

#                 "intent": "Emotional Sharing",

#                 "emotion": "Anger",

#                 "need": "Understanding",

#                 "conversation_stage": "Deepening",

#                 "confidence": 0.95

#             })

#         # ---------------- Celebration ----------------

#         elif any(word in text for word in [

#             "selected",
#             "won",
#             "promotion",
#             "passed",
#             "success"

#         ]):

#             result.update({

#                 "intent": "Celebration",

#                 "emotion": "Joy",

#                 "need": "Celebrate",

#                 "conversation_stage": "Important Moment",

#                 "confidence": 0.99

#             })

#         # ---------------- Help ----------------

#         elif any(word in text for word in [

#             "help",
#             "advice",
#             "suggest",
#             "guide"

#         ]):

#             result.update({

#                 "intent": "Help Seeking",

#                 "emotion": "Neutral",

#                 "need": "Guidance",

#                 "conversation_stage": "Problem Solving",

#                 "confidence": 0.96

#             })

#         return result