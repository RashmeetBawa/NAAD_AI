import random

from engines.scoring_engine import ScoringEngine


class DecisionEngine:

    def __init__(self):

        self.scorer = ScoringEngine()

    # ---------------------------------------------------------

    def decide(

        self,

        responses,

        personalities,

        learning,

        relationship,

        reasoning,

        candidates=5

    ):

        best_response = None

        best_score = -999

        # -----------------------------------------------
        # Generate multiple candidate responses
        # -----------------------------------------------

        for _ in range(candidates):

            candidate = {

                "opening": random.choice(
                    responses.get("opening", [""])
                ),

                "validation": random.choice(
                    responses.get("validation", [""])
                ),

                "curiosity": random.choice(
                    responses.get("curiosity", [""])
                ),

                "ending": random.choice(
                    responses.get("ending", [""])
                )

            }

            # ------------------------------------------
            # Score this candidate
            # ------------------------------------------

            score = 0

            score += self.scorer.calculate_score(

                candidate["opening"],

                personalities,

                learning,

                relationship,

                reasoning

            )

            score += self.scorer.calculate_score(

                candidate["validation"],

                personalities,

                learning,

                relationship,

                reasoning

            )

            score += self.scorer.calculate_score(

                candidate["curiosity"],

                personalities,

                learning,

                relationship,

                reasoning

            )

            score += self.scorer.calculate_score(

                candidate["ending"],

                personalities,

                learning,

                relationship,

                reasoning

            )

            # ------------------------------------------

            if score > best_score:

                best_score = score

                best_response = candidate

        return {

            "candidate": best_response,

            "score": best_score

        }