import random


class CompanionPersonalityEngine:

    def analyse(self, blueprint, companion_model):

        relationship = companion_model.get("relationship", "").lower()
        traits = [
            trait.lower()
            for trait in companion_model.get("traits", [])
        ]

        opening = ""
        validation = ""
        curiosity = ""
        ending = ""

        # ---------------- OPENING ----------------

        if blueprint["opening"] == "Celebrate Mood":

            opening = random.choice([
                "😊 That's wonderful to hear.",
                "That makes me smile.",
                "I'm really happy hearing that.",
                "Looks like today treated you well."
            ])

        elif blueprint["opening"] == "Gentle Presence":

            opening = random.choice([
                "I'm right here.",
                "Take your time.",
                "I'm listening.",
                "You don't have to rush."
            ])

        else:

            opening = random.choice([
                "Hi.",
                "Hey.",
                "Good to see you.",
                "I'm here."
            ])

        # ---------------- RELATIONSHIP ----------------

        if "brother" in relationship:

            validation = random.choice([
                "You know I've got your back.",
                "We'll figure this out together.",
                "I'm always on your side."
            ])

        elif "sister" in relationship:

            validation = random.choice([
                "I'm really glad you told me.",
                "Thank you for trusting me.",
                "You never have to hide your feelings from me."
            ])

        elif "mentor" in relationship:

            validation = random.choice([
                "Let's understand this carefully.",
                "Thank you for sharing honestly.",
                "Every challenge teaches something."
            ])

        elif "friend" in relationship:

            validation = random.choice([
                "I'm really glad you're talking to me.",
                "Tell me everything.",
                "I'm here for you."
            ])

        elif "parent" in relationship:

            validation = random.choice([
                "I'm proud that you're sharing this.",
                "You don't have to carry everything alone.",
                "I'm always here for you."
            ])

        else:

            validation = random.choice([
                "I'm listening.",
                "Thank you for sharing.",
                "I'm here with you."
            ])

        # ---------------- CURIOSITY ----------------      

        conversation_goal = blueprint.get("curiosity", "")

        if conversation_goal == "Explore Gently":

            curiosity = random.choice([

                "Would you like to tell me what happened?",

                "I'm here to listen whenever you're ready.",

                "Take your time. What made today difficult?",

                "What has been on your mind today?"

            ])

        elif conversation_goal == "Ask About Experience":

            if "funny" in traits:

                curiosity = random.choice([

                    "So... what adventure happened today? 😄",

                    "Alright, tell me the whole story.",

                    "I have a feeling something interesting happened."

                ])

            else:

                curiosity = random.choice([

                    "What happened today?",

                    "I'd love to hear about your day.",

                    "Tell me how things went."

                ])

        else:

            curiosity = random.choice([

                "Tell me more.",

                "Help me understand.",

                "I'd like to know more."

            ])

        # ---------------- ENDING ----------------

        if "protective" in traits:

            ending = random.choice([
                "You're not alone.",
                "We'll face this together.",
                "I'll stay with you."
            ])

        elif "patient" in traits:

            ending = random.choice([
                "Take all the time you need.",
                "There's no rush.",
                "I'm listening."
            ])

        elif "motivational" in traits:

            ending = random.choice([
                "I believe in you.",
                "You've handled difficult things before.",
                "One step at a time."
            ])

        else:

            ending = random.choice([
                "I'm here.",
                "Take your time.",
                "Whenever you're ready."
            ])

        return {

            "engine": "Companion Personality",

            "opening": opening,

            "validation": validation,

            "curiosity": curiosity,

            "ending": ending

        }