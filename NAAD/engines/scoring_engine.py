import random


class ScoringEngine:

    def __init__(self):

        pass

    # ----------------------------------------------------------

    def score(

        self,

        responses,

        personalities,

        learning,

        relationship,

        reasoning

    ):

        best = {}

        best["opening"] = self.best_sentence(
            responses.get("opening", []),
            personalities,
            learning,
            relationship,
            reasoning
        )

        best["validation"] = self.best_sentence(
            responses.get("validation", []),
            personalities,
            learning,
            relationship,
            reasoning
        )

        best["curiosity"] = self.best_sentence(
            responses.get("curiosity", []),
            personalities,
            learning,
            relationship,
            reasoning
        )

        best["ending"] = self.best_sentence(
            responses.get("ending", []),
            personalities,
            learning,
            relationship,
            reasoning
        )

        return best

    # ----------------------------------------------------------

    def best_sentence(

        self,

        candidates,

        personalities,

        learning,

        relationship,

        reasoning

    ):

        if not candidates:

            return ""

        highest_score = -1

        winner = random.choice(candidates)

        for sentence in candidates:

            score = self.calculate_score(

                sentence,

                personalities,

                learning,

                relationship,

                reasoning

            )

            if score > highest_score:

                highest_score = score

                winner = sentence

        return winner

    # ----------------------------------------------------------

    def calculate_score(

        self,

        sentence,

        personalities,

        learning,

        relationship,

        reasoning

    ):

        score = 50

        # ------------------------------------------
        # Relationship
        # ------------------------------------------

        trust = relationship.get(
            "trust_score",
            50
        )

        score += trust * 0.2

        # ------------------------------------------
        # Learning
        # ------------------------------------------

        if learning.get("likes_questions", True):

            if "?" in sentence:

                score += 12

        else:

            if "?" in sentence:

                score -= 12

        if learning.get("likes_validation", True):

            validation_words = [

                "understand",

                "valid",

                "sorry",

                "hear",

                "here"

            ]

            if any(

                word in sentence.lower()

                for word in validation_words

            ):

                score += 10

        # ------------------------------------------
        # Personality
        # ------------------------------------------

        warmth = 0

        humour = 0

        for personality in personalities:

            warmth += personality.get(

                "warmth",

                0

            )

            humour += personality.get(

                "humour",

                0

            )

        if warmth > 7:

            score += 8

        if humour > 7:

            funny_words = [

                "haha",

                "😂",

                "😄",

                "smile"

            ]

            if any(

                word in sentence.lower()

                for word in funny_words

            ):

                score += 6

        # ------------------------------------------
        # Reasoning Priority
        # ------------------------------------------

        if reasoning.get(

            "priority",

            "Normal"

        ) == "High":

            short = len(sentence.split())

            if short < 12:

                score += 5

        return score