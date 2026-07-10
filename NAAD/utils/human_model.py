import json
import os

FILE_PATH = "data/human_model.json"


def create_human_model(
    name,
    buddy_name="",
    buddy_type="",
    relationship="",
    traits=None,
    reason="",
    expectations=None
):

    if traits is None:
        traits = []

    if expectations is None:
        expectations = []

    model = {

        "identity": {

            "name": name

        },

        "companion_model": {

            "name": buddy_name,
            "type": buddy_type,
            "relationship": relationship,
            "traits": traits,
            "reason": reason,
            "expectations": expectations

        },

        "behaviour": {

            "interaction_count": 0,
            "average_message_length": 0,
            "average_response_time": 0,
            "active_hours": [],
            "conversation_depth": 0

        },

        "context": {

            "projects": [],
            "goals": [],
            "important_events": [],
            "relationships": [],
            "current_focus": ""

        },

        "memory": {

            "short_term": [],
            "long_term": []

        },

        "human_state": {

            "energy": "Unknown",
            "engagement": "Unknown",
            "focus": "Unknown"

        },

        "resonance": {

            "overall": 100,
            "communication": 100,
            "routine": 100,
            "behaviour": 100

        }

    }

    with open(FILE_PATH, "w") as f:
        json.dump(model, f, indent=4)

    return model
