class LearningEngine:

    def analyse(

        self,

        conversation_understanding,

        observation,

        relationship,

        human

    ):

        learnings = []

        emotion = conversation_understanding.get(

            "emotion",

            "Neutral"

        )

        intent = conversation_understanding.get(

            "intent",

            "Conversation"

        )

        observations = observation.get(

            "observations",

            []

        )

        trust = relationship.get(

            "trust",

            50

        )

        # ---------------- Emotion ----------------

        if emotion == "Positive":

            learnings.append(

                "Positive conversations increase engagement."

            )

        elif emotion == "Sad":

            learnings.append(

                "Empathy is more helpful than advice."

            )

        elif emotion == "Anger":

            learnings.append(

                "Stay calm and avoid judgement."

            )

        elif emotion == "Fatigue":

            learnings.append(

                "Short supportive conversations work better."

            )

        # ---------------- Behaviour ----------------

        if "Communication is shorter than usual." in observations:

            learnings.append(

                "The user communicates less when emotionally affected."

            )

        if "Voice energy is lower than normal." in observations:

            learnings.append(

                "Voice energy dropped below the normal baseline."

            )

        if "Long pauses were detected while speaking." in observations:

            learnings.append(

                "The user pauses before expressing thoughts."

            )

        # ---------------- Relationship ----------------

        if trust > 60:

            learnings.append(

                "The relationship is becoming stronger."

            )

        if intent == "Celebration":

            learnings.append(

                "Remember to celebrate achievements."

            )

        return {

            "engine": "Learning",

            "confidence": 0.93,

            "new_learnings": learnings

        }