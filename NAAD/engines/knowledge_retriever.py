import random


class KnowledgeRetriever:

    def retrieve(

        self,

        knowledge

    ):

        response = knowledge["response"]

        learning = knowledge["learning"]

        personalities = knowledge["personalities"]

        relationship = knowledge["relationship"]

        chosen = {}

        # ---------------------------------------------------
        # OPENING
        # ---------------------------------------------------

        chosen["opening"] = random.choice(

            response.get("opening", [""])

        )

        # ---------------------------------------------------
        # VALIDATION
        # ---------------------------------------------------

        if learning.get("likes_validation", True):

            chosen["validation"] = random.choice(

                response.get("validation", [""])

            )

        else:

            chosen["validation"] = ""

        # ---------------------------------------------------
        # CURIOSITY
        # ---------------------------------------------------

        if learning.get("likes_questions", True):

            chosen["curiosity"] = random.choice(

                response.get("curiosity", [""])

            )

        else:

            chosen["curiosity"] = ""

        # ---------------------------------------------------
        # ENDING
        # ---------------------------------------------------

        chosen["ending"] = random.choice(

            response.get("ending", [""])

        )

        # ---------------------------------------------------
        # Personality Weights
        # ---------------------------------------------------

        chosen["warmth"] = 0

        chosen["humour"] = 0

        chosen["emoji"] = False

        for personality in personalities:

            chosen["warmth"] += personality.get(
                "warmth",
                0
            )

            chosen["humour"] += personality.get(
                "humour",
                0
            )

            if personality.get("emoji", False):

                chosen["emoji"] = True

        # ---------------------------------------------------
        # Trust
        # ---------------------------------------------------

        chosen["trust"] = relationship.get(
            "trust_score",
            50
        )

        return chosen