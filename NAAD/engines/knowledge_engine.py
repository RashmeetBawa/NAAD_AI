import json
import os


class KnowledgeEngine:

    def __init__(self):

        self.base = "data/knowledge"

    # ------------------------------------------------------------

    def _load_json(self, folder, filename):

        path = os.path.join(
            self.base,
            folder,
            f"{filename.lower()}.json"
        )

        if not os.path.exists(path):
            return {}

        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    # ------------------------------------------------------------

    def get_response(self, emotion):

        return self._load_json(
            "responses",
            emotion
        )

    # ------------------------------------------------------------

    def get_personality(self, trait):

        return self._load_json(
            "personalities",
            trait
        )

    # ------------------------------------------------------------

    def get_reasoning(self, goal):

        return self._load_json(
            "reasoning",
            goal
        )

    # ------------------------------------------------------------

    def get_communication(self, style):

        return self._load_json(
            "communication",
            style
        )

    # ============================================================
    #                KNOWLEDGE RETRIEVAL
    # ============================================================

    def retrieve(

        self,

        emotion,

        blueprint,

        companion_traits,

        communication_style,

        learning,

        relationship

    ):

        knowledge = {}

        # --------------------------------------------------------

        knowledge["response"] = self.get_response(
            emotion
        )

        # --------------------------------------------------------

        knowledge["communication"] = self.get_communication(
            communication_style
        )

        # --------------------------------------------------------

        goal = blueprint.get(
            "ending",
            "support"
        ).lower().replace(" ", "_")

        knowledge["reasoning"] = self.get_reasoning(
            goal
        )

        # --------------------------------------------------------

        personalities = []

        for trait in companion_traits:

            personality = self.get_personality(trait)

            if personality:

                personalities.append(personality)

        knowledge["personalities"] = personalities

        # --------------------------------------------------------

        knowledge["learning"] = learning

        knowledge["relationship"] = relationship

        return knowledge