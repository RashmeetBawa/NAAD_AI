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

    def get_model(self):

        return self.load()