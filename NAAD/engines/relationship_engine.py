import json
import os
from datetime import datetime


FILE_PATH = "data/relationship.json"


class RelationshipEngine:

    def __init__(self):

        if not os.path.exists(FILE_PATH):
            self.create_relationship()

    def create_relationship(self):

        relationship = {

            "relationship_age_days": 0,

            "interaction_count": 0,

            "trust": 50,

            "comfort": 50,

            "familiarity": 50,

            "preferred_style": "Warm",

            "preferred_mode": "Voice",

            "humour_level": 50,

            "conversation_depth": 0,

            "initiative_score": 50,

            "last_interaction": None,

            "usual_time": "",

            "important_moments": []

        }

        self.save(relationship)

    def load(self):

        with open(FILE_PATH, "r") as file:
            return json.load(file)

    def save(self, relationship):

        with open(FILE_PATH, "w") as file:
            json.dump(relationship, file, indent=4)

    # def update_after_conversation(self):

    def update_after_conversation(

        self,

        conversation_understanding,

        learning

    ):

        relationship = self.load()

        relationship["interaction_count"] += 1

        emotion = conversation_understanding.get(
            "emotion",
            "Neutral"
        )

        intent = conversation_understanding.get(
            "intent",
            "Conversation"
        )

        # --------------------------------------------
        # Trust grows faster when user opens up
        # --------------------------------------------

        if emotion in [
            "Sad",
            "Negative",
            "Fatigue",
            "Anxiety"
        ]:

            relationship["trust"] = min(
                relationship["trust"] + 2,
                100
            )

            relationship["comfort"] = min(
                relationship["comfort"] + 2,
                100
            )

        else:

            relationship["trust"] = min(
                relationship["trust"] + 1,
                100
            )

            relationship["comfort"] = min(
                relationship["comfort"] + 1,
                100
            )

        # --------------------------------------------
        # Familiarity
        # --------------------------------------------

        if learning.get("confidence", 0) >= 0.8:

            relationship["familiarity"] = min(
                relationship["familiarity"] + 1,
                100
            )

        # --------------------------------------------
        # Conversation Depth
        # --------------------------------------------

        if intent in [
            "Emotional Sharing",
            "Help Seeking"
        ]:

            relationship["conversation_depth"] = min(
                relationship["conversation_depth"] + 2,
                100
            )

        else:

            relationship["conversation_depth"] = min(
                relationship["conversation_depth"] + 1,
                100
            )

        # --------------------------------------------
        # Initiative Score
        # --------------------------------------------

        if intent == "Greeting":

            relationship["initiative_score"] = min(
                relationship["initiative_score"] + 1,
                100
            )

        # --------------------------------------------
        # Last Interaction
        # --------------------------------------------

        relationship["last_interaction"] = str(
            datetime.now()
        )

        # relationship["interaction_count"] += 1

        # relationship["trust"] = min(
        #     relationship["trust"] + 1,
        #     100
        # )

        # relationship["comfort"] = min(
        #     relationship["comfort"] + 1,
        #     100
        # )

        # relationship["familiarity"] = min(
        #     relationship["familiarity"] + 1,
        #     100
        # )

        # relationship["last_interaction"] = str(
        #     datetime.now()
        # )

        self.save(relationship)

        return relationship

    def get_relationship(self):

        return self.load()