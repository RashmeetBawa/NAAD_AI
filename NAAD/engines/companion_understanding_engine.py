class CompanionUnderstandingEngine:

    def analyse(self, relationship, description):

        text = description.lower()

        companion = {
            "relationship": relationship,
            "traits": [],
            "communication_style": "",
            "boundaries": [],
            "expectations": []
        }

        # ---------------- TRAITS ----------------

        trait_keywords = {

            "Funny": ["funny", "humorous", "jokes", "make me laugh"],
            "Calm": ["calm", "peaceful", "relaxed", "gentle"],
            "Protective": ["protective", "protect", "stand by me"],
            "Patient": ["patient", "understanding", "takes time"],
            "Good Listener": ["listen", "hear me", "listening"],
            "Motivational": ["motivate", "encourage", "push me"],
            "Empathetic": ["understand me", "empathetic", "feel my emotions"],
            "Honest": ["honest", "truthful"],
            "Loyal": ["loyal", "always there"],
            "Kind": ["kind", "caring", "sweet"],
            "Playful": ["playful", "tease", "play around"],
            "Logical": ["logical", "rational"],
            "Wise": ["wise", "mature"],
            "Positive": ["positive", "optimistic"],
            "Confident": ["confident", "strong"],
            "Respectful": ["respect", "respectful"],
            "Supportive": ["support", "supportive"],
            "Reliable": ["reliable", "dependable"],
            "Curious": ["curious", "asks questions"],
            "Creative": ["creative", "imaginative"]
        }

        for trait, keywords in trait_keywords.items():
            if any(word in text for word in keywords):
                companion["traits"].append(trait)

        # ---------------- COMMUNICATION STYLE ----------------

        if any(word in text for word in [
            "soft", "gentle", "calm voice"
        ]):
            companion["communication_style"] = "Gentle"

        elif any(word in text for word in [
            "energetic", "excited"
        ]):
            companion["communication_style"] = "Energetic"

        elif any(word in text for word in [
            "logical", "straightforward"
        ]):
            companion["communication_style"] = "Logical"

        elif any(word in text for word in [
            "funny", "joking"
        ]):
            companion["communication_style"] = "Humorous"

        # ---------------- BOUNDARIES ----------------

        if "judge" in text:
            companion["boundaries"].append("Never judges")

        if "force" in text:
            companion["boundaries"].append("Never forces advice")

        if "pressure" in text:
            companion["boundaries"].append("Doesn't pressure")

        # ---------------- EXPECTATIONS ----------------

        expectation_keywords = {

            "Remembers important things": [
                "remember",
                "important things"
            ],

            "Checks in proactively": [
                "check on me",
                "check in"
            ],

            "Supports during stress": [
                "stress",
                "stressed"
            ],

            "Always listens": [
                "listen",
                "hear me"
            ],

            "Motivates gently": [
                "motivate",
                "encourage"
            ]
        }

        for expectation, keywords in expectation_keywords.items():
            if any(word in text for word in keywords):
                companion["expectations"].append(expectation)

        return companion