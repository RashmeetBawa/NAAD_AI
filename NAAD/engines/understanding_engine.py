class UnderstandingEngine:

    def __init__(self):
        pass

    def analyse(self, observation, human_model):

        observations = observation["observations"]

        user = human_model.get(
            "identity",
            {}
        ).get(
            "name",
            "User"
        )

        understanding = []

        confidence = 0.60

        # ----------------------------------------

        if (
            "Voice energy is lower than normal." in observations
            and
            "Long pauses were detected while speaking." in observations
        ):

            understanding.append(
                "The user appears mentally fatigued."
            )

            confidence += 0.15

        # ----------------------------------------

        if (
            "Communication is shorter than usual." in observations
            and
            "Very little interaction detected." in observations
        ):

            understanding.append(
                "The user seems socially withdrawn today."
            )

            confidence += 0.15

        # ----------------------------------------

        if len(understanding) == 0:

            understanding.append(
                "No significant behavioural change detected."
            )

        summary = (
            f"{user} is showing behavioural patterns that differ "
            "from their recent baseline."
        )

        return {

            "engine": "Understanding",

            "summary": summary,

            "confidence": round(confidence, 2),

            "understanding": understanding

        }