class ReasoningEngine:

    def __init__(self):
        pass

    # --------------------------------------------------------

    def analyse(

        self,

        conversation_understanding,

        understanding,

        human_model

    ):

        topic = conversation_understanding.get(
            "topic",
            "General"
        )

        emotion = conversation_understanding.get(
            "emotion",
            "Neutral"
        )

        intent = conversation_understanding.get(
            "intent",
            "Conversation"
        )

        need = conversation_understanding.get(
            "need",
            "Connection"
        )

        risk = conversation_understanding.get(
            "risk",
            "Low"
        )

        energy = conversation_understanding.get(
            "energy",
            "Normal"
        )

        stage = conversation_understanding.get(
            "conversation_stage",
            "Opening"
        )

        observations = understanding.get(
            "understanding",
            []
        )

        companion = human_model.get(
            "companion_model",
            {}
        )

        reasoning = []

        guidance = ""

        conversation_style = "Warm"

        response_mode = "Support"

        priority = "Normal"

        # =====================================================
        # RISK
        # =====================================================

        if risk == "High":

            priority = "Critical"

            response_mode = "Safety"

            conversation_style = "Calm"

            guidance = (
                "Focus completely on emotional safety."
            )

            reasoning.append(
                "Immediate emotional support required."
            )

        # =====================================================
        # FATIGUE
        # =====================================================

        elif emotion == "Fatigue":

            conversation_style = "Gentle"

            priority = "High"

            response_mode = "Comfort"

            guidance = (
                "Don't overload the user. Encourage rest before solving problems."
            )

            reasoning.append(
                "User is mentally exhausted."
            )

        # =====================================================
        # ANXIETY
        # =====================================================

        elif emotion == "Anxiety":

            conversation_style = "Calm"

            priority = "High"

            response_mode = "Coach"

            guidance = (
                "Break the problem into small achievable steps."
            )

            reasoning.append(
                "Reduce overwhelm first."
            )

        # =====================================================
        # SADNESS
        # =====================================================

        elif emotion == "Sad":

            conversation_style = "Warm"

            response_mode = "Comfort"

            guidance = (
                "Validate emotions before giving advice."
            )

            reasoning.append(
                "User needs emotional reassurance."
            )

        # =====================================================
        # ANGER
        # =====================================================

        elif emotion == "Anger":

            conversation_style = "Calm"

            response_mode = "Listen"

            guidance = (
                "Allow the user to express feelings first."
            )

            reasoning.append(
                "Do not argue or solve immediately."
            )

        # =====================================================
        # STUDIES
        # =====================================================

        if topic == "Studies":

            response_mode = "Study Coach"

            reasoning.append(
                "Academic guidance may help."
            )

            guidance = (
                "Suggest breaking studies into small sessions and prioritising one subject at a time."
            )

        # =====================================================
        # CAREER
        # =====================================================

        elif topic == "Career":

            response_mode = "Career Coach"

            reasoning.append(
                "Career planning is needed."
            )

            guidance = (
                "Help evaluate options instead of choosing for the user."
            )

        # =====================================================
        # RELATIONSHIP
        # =====================================================

        elif topic == "Relationship":

            response_mode = "Emotional Support"

            reasoning.append(
                "Relationship emotions require empathy."
            )

            guidance = (
                "Listen first. Avoid giving immediate solutions."
            )

        # =====================================================
        # FAMILY
        # =====================================================

        elif topic == "Family":

            response_mode = "Support"

            reasoning.append(
                "Family concerns often require patience."
            )

            guidance = (
                "Encourage healthy communication."
            )

        # =====================================================
        # HEALTH
        # =====================================================

        elif topic == "Health":

            response_mode = "Support"

            reasoning.append(
                "Health concerns should be handled carefully."
            )

            guidance = (
                "Offer support without making medical claims."
            )

        # =====================================================
        # LOW ENERGY
        # =====================================================

        if energy == "Low":

            conversation_style = "Gentle"

            reasoning.append(
                "Keep replies short."
            )

        # =====================================================
        # DEEP CONVERSATION
        # =====================================================

        if stage == "Deepening":

            reasoning.append(
                "Encourage deeper sharing."
            )

        # =====================================================
        # HELP SEEKING
        # =====================================================

        if intent == "Help Seeking":

            reasoning.append(
                "Provide practical suggestions."
            )

        # =====================================================
        # OBSERVATION ENGINE
        # =====================================================

        if "The user appears mentally fatigued." in observations:

            reasoning.append(
                "Reduce cognitive load."
            )

        if "The user seems socially withdrawn today." in observations:

            reasoning.append(
                "Keep asking open-ended questions."
            )

        # =====================================================

        return {

            "engine": "Reasoning",

            "priority": priority,

            "conversation_style": conversation_style,

            "response_mode": response_mode,

            "guidance": guidance,

            "companion": companion,

            "reasoning": reasoning

        }

# class ReasoningEngine:

#     def __init__(self):
#         pass

#     def analyse(self, understanding, human_model):

#         thoughts = understanding["understanding"]

#         companion = human_model.get(
#             "companion_model",
#             {}
#         )

#         reasoning = []

#         conversation_style = "Normal"

#         priority = "Normal"

#         # ------------------------------

#         if "The user appears mentally fatigued." in thoughts:

#             reasoning.append(
#                 "Speak slowly and don't overwhelm the user."
#             )

#             conversation_style = "Calm"

#             priority = "High"

#         # ------------------------------

#         if "The user seems socially withdrawn today." in thoughts:

#             reasoning.append(
#                 "Encourage conversation naturally without pressure."
#             )

#             conversation_style = "Warm"

#         # ------------------------------

#         if len(reasoning) == 0:

#             reasoning.append(
#                 "Continue normal conversation."
#             )

#         return {

#             "engine": "Reasoning",

#             "priority": priority,

#             "conversation_style": conversation_style,

#             "companion": companion,

#             "reasoning": reasoning

#         }