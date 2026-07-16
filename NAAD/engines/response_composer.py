import random
class ResponseComposer:

    def __init__(self):
        pass

    # ---------------------------------------------------------

    def compose(

            self,

            response,

            personalities,

            communication,

            reasoning,

            learning,

            relationship,

            observation,

            understanding,

            companion_name,

            companion_style,

            conversation_goal,

            conversation_strategy,

            user_message=""

    ):

        final_response = []

        # -------------------------------------------------
        # OPENING
        # -------------------------------------------------

        if response.get("opening"):

            opening = random.choice(
                response["opening"]
            )

            final_response.append(opening)

        # -------------------------------------------------
        # VALIDATION
        # -------------------------------------------------

        if learning.get("likes_validation", True):

            if response.get("validation"):

                validation = random.choice(
                    response["validation"]
                )

                final_response.append(validation)

        # -------------------------------------------------
        # CURIOSITY
        # -------------------------------------------------

        if learning.get("likes_questions", True):

            # if response.get("curiosity"):

            #     curiosity = random.choice(
            #         response["curiosity"]
            #     )

            if response.get("curiosity") and not response.get("message"):
                curiosity = random.choice(response["curiosity"])
                final_response.append(curiosity)

                # final_response.append(curiosity)

        # -------------------------------------------------
        # ENDING
        # -------------------------------------------------

        if response.get("ending"):

            ending = random.choice(
                response["ending"]
            )

            final_response.append(ending)

        # -------------------------------------------------
        # APPLY PERSONALITIES
        # -------------------------------------------------

        text = "\n\n".join(final_response)

        # user_message = response.get("message", "")

        if user_message:
            if "because" in user_message.lower():
                text += "\n\nCan you tell me more about that?"
            elif len(user_message.split()) > 12:
                text += "\n\nI want to understand better. What has this been like for you?"

        # -----------------------------------------
        # Observation Awareness
        # -----------------------------------------

        # if observation:

        #     important = observation[0]

        #     text += f"\n\nI noticed {important.lower()}"

        # -----------------------------------------
        # Human Understanding
        # -----------------------------------------

        # if understanding:

        #     thought = understanding[0]

        #     if thought not in text:

        #         text += f"\n\n{thought}"

        # # -----------------------------------------
        # # Companion Identity
        # # -----------------------------------------

        # if companion_name:

        #     text += f"\n\nAs your {companion_name.lower()}, I'm with you."

        # # -----------------------------------------
        # # Conversation Goal
        # # -----------------------------------------

        # if conversation_goal == "Provide Support":

        #     text += "\n\nLet's work through this together."

        # elif conversation_goal == "Explore":

        #     text += "\n\nTell me a little more."

        # elif conversation_goal == "Celebrate":

        #     text += "\n\nI'm genuinely happy for you."

        # if reasoning.get("guidance"):

        #     text += "\n\n" + reasoning["guidance"]

        text = self.apply_personality(
            text,
            personalities
        )

        # -------------------------------------------------
        # APPLY COMMUNICATION STYLE
        # -------------------------------------------------

        text = self.apply_communication(
            text,
            communication
        )

        # -------------------------------------------------
        # APPLY RELATIONSHIP
        # -------------------------------------------------

        text = self.apply_relationship(
            text,
            relationship
        )

        return text

    # =========================================================

    def apply_personality(

        self,

        text,

        personalities

    ):

        warmth = 0
        humour = 0
        emoji = False

        for personality in personalities:

            warmth += personality.get("warmth", 0)

            humour += personality.get("humour", 0)

            if personality.get("emoji", False):

                emoji = True

        # ---------------- Warmth ----------------

        # if warmth >= 8:

        #     text += "\n\nI'm here with you."

        if warmth >= 8:

            additions = [

                "We'll get through this together.",

                "You don't have to figure everything out today.",

                "I'm staying with you through this.",

                "One step at a time—we'll work through it."

            ]

            text += "\n\n" + random.choice(additions)

        # ---------------- Humour ----------------

        # if humour >= 8:

        #     text += "\n\n🙂"

        if humour >= 8:

            jokes = [

                "And hey... don't let your brain bully you. 😄",

                "We'll beat this one together. 🙂",

                "Even difficult days eventually end."

            ]

            text += "\n\n" + random.choice(jokes)

        # ---------------- Emoji ----------------

        if emoji:

            text += " 💙"

        return text

    # =========================================================

    def apply_communication(

        self,

        text,

        communication

    ):

        if communication.get("sentence_length") == "short":

            return text

        if communication.get("sentence_length") == "long":

            text += "\n\nTake your time. I'm listening."

        return text

    # =========================================================

    def apply_relationship(

        self,

        text,

        relationship

    ):

        trust = relationship.get(
            "trust_score",
            50
        )

        if trust > 80:

            text += "\n\nYou've got me."

        elif trust > 60:

            text += "\n\nI'm always here."

        return text