class BaselineEngine:

    def analyse(self, human_model):

        voice = human_model.get("voice", {})
        behaviour = human_model.get("behaviour", {})

        baseline = {}

        baseline["voice_energy"] = voice.get("energy", "Unknown")

        baseline["average_volume"] = voice.get(
            "average_volume",
            0
        )

        baseline["message_length"] = behaviour.get(
            "metrics",
            {}
        ).get(
            "average_message_length",
            0
        )

        baseline["reply_time"] = behaviour.get(
            "metrics",
            {}
        ).get(
            "average_reply_time",
            0
        )

        return baseline