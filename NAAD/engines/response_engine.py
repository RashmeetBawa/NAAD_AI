class ResponseEngine:

    def generate(
        self,
        blueprint,
        personality,
        reasoning
    ):

        parts = []

        # Opening
        if personality.get("opening"):
            parts.append(personality["opening"])

        # Validation
        if personality.get("validation"):
            parts.append(personality["validation"])

        # Curiosity
        if personality.get("curiosity"):
            parts.append(personality["curiosity"])

        # Ending
        if personality.get("ending"):
            parts.append(personality["ending"])

        return "\n\n".join(parts)