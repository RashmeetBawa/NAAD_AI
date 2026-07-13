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

    def update_after_conversation(self):

        relationship = self.load()

        relationship["interaction_count"] += 1

        relationship["trust"] = min(
            relationship["trust"] + 1,
            100
        )

        relationship["comfort"] = min(
            relationship["comfort"] + 1,
            100
        )

        relationship["familiarity"] = min(
            relationship["familiarity"] + 1,
            100
        )

        relationship["last_interaction"] = str(
            datetime.now()
        )

        self.save(relationship)

        return relationship

    def get_relationship(self):

        return self.load()