class ObservationEngine:

    def analyse(self, human_model, baseline, vision=None):

        observations = []

        voice = human_model.get("voice", {})
        behaviour = human_model.get("behaviour", {})

        # ------------------------
        # Voice
        # ------------------------

        if voice.get("energy") == "Low":

            observations.append(
                "Voice energy is lower than normal."
            )

        if voice.get("silence_ratio", 0) > 0.80:

            observations.append(
                "Long pauses were detected while speaking."
            )

        # ------------------------
        # Behaviour
        # ------------------------

        metrics = behaviour.get("metrics", {})

        if metrics.get("average_message_length", 0) < 20:

            observations.append(
                "Communication is shorter than usual."
            )

        if metrics.get("message_count", 0) == 0:

            observations.append(
                "Very little interaction detected."
            )

        # ------------------------
        # Vision
        # ------------------------

        if vision:

            vision_obs = vision.get("observation", {})

            if vision_obs.get("eye_contact") == "Poor":

                observations.append(
                    "Reduced eye contact was observed."
                )

            if vision_obs.get("fatigue") == "High":

                observations.append(
                    "Visible facial fatigue was detected."
                )

            if vision_obs.get("engagement") == "Low":

                observations.append(
                    "Low visual engagement was observed."
                )

            if vision_obs.get("smile") == "Frequent":

                observations.append(
                    "The user smiled frequently during interaction."
                )

        # ------------------------

        return {

            "engine": "Observation",

            "observations": observations

        }