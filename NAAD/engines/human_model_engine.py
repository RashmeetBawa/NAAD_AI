import json
import os


class HumanModelEngine:

    def __init__(self):

        self.file = "data/human_model.json"

    # ------------------------

    def load(self):

        if not os.path.exists(self.file):

            return {}

        with open(self.file, "r") as f:

            try:
                return json.load(f)
            except:
                return {}

    # ------------------------

    def save(self, model):

        with open(self.file, "w") as f:

            json.dump(model, f, indent=4)

    # ------------------------

    def update_voice(self, voice):

        model = self.load()

        model["voice"] = voice

        self.save(model)

    # ------------------------

    def update_behaviour(self, behaviour):

        model = self.load()

        model["behaviour"] = behaviour

        self.save(model)

    # ------------------------

    def update_memory(self, memory):

        model = self.load()

        model["memory"] = memory

        self.save(model)

    # ------------------------

    def update_vision(self, vision):

        model = self.load()

        model["vision"] = vision

        self.save(model)

    # ------------------------

    def update_state(self, conversation_understanding):

        model = self.load()

        model["human_state"] = {

            "emotion": conversation_understanding.get(
                "emotion",
                "Unknown"
            ),

            "energy": conversation_understanding.get(
                "energy",
                "Unknown"
            ),

            "need": conversation_understanding.get(
                "need",
                "Unknown"
            ),

            "topic": conversation_understanding.get(
                "topic",
                "General"
            ),

            "risk": conversation_understanding.get(
                "risk",
                "Low"
            )

        }

        self.save(model)

    def update_context(

    self,

    conversation_understanding

):

        model = self.load()

        if "context" not in model:

            model["context"] = {}

        model["context"]["current_focus"] = (
            conversation_understanding.get(
                "topic",
                ""
            )
        )

        model["context"]["last_emotion"] = (
            conversation_understanding.get(
                "emotion",
                ""
            )
        )

        model["context"]["last_need"] = (
            conversation_understanding.get(
                "need",
                ""
            )
        )

        self.save(model)

    def ensure_profile(self):

        model = self.load()

        if "identity" not in model:
            model["identity"] = {}

        if "companion_model" not in model:
            model["companion_model"] = {}

        # ------------------------------
        # Ask Name
        # ------------------------------

        if model["identity"].get("name", "") == "":

            print("\n🌸 Welcome to NAAD 🌸\n")

            name = input(
                "What should I call you?\nYou : "
            )

            model["identity"]["name"] = name

        # ------------------------------
        # Ask Companion Preference
        # ------------------------------

        if model["companion_model"].get(
            "relationship",
            ""
        ) == "":

            print("\nHow would you like NAAD to be?\n")

            print("1. Friend 😊")
            print("2. Sister ❤️")
            print("3. Mentor 🌱")
            print("4. Just NAAD 🤍")

            choice = input("\nChoice : ")

            mapping = {

                "1": "Friend",

                "2": "Sister",

                "3": "Mentor",

                "4": "Companion"

            }

            relationship = mapping.get(
                choice,
                "Companion"
            )

            model["companion_model"]["relationship"] = relationship

        self.save(model)

        return model

    def get_model(self):

        return self.load()