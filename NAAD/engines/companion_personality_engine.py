import random
class CompanionPersonalityEngine:

    def analyse(self, blueprint, companion_model):

        companion_type = companion_model.get("type", "Friend")

        opening = ""
        validation = ""
        curiosity = ""
        ending = ""

        # ---------------- DAD ----------------

        if companion_type == "Family Member":

            if blueprint["opening"] == "Celebrate Mood":
                opening = random.choice([
                     "😊 That's wonderful to hear.",
                     "That makes me smile.",
                     "I'm really happy hearing that.",
                     "Looks like today treated you well."
               ])

                

            elif blueprint["opening"] == "Gentle Presence":
                opening = random.choice([
                 "Come here for a moment.",
                 "I'm right here.",
                 "Take a breath, I'm listening.",
                 "Let's sit together for a minute."
             ])


            else:
                opening = random.choice([
                "Hey.",
                "Hi, it's good to see you.",
                "Hi, it's good to see you.",
                "Hi, how are you feeling today?"
             ])

             validation = random.choice([
                "I'm really glad you're talking to me.",
                "Thank you for sharing this with me.",
                "I always appreciate hearing what's on your mind.",
                "You never have to hide things from me."
             ])

            curiosity = random.choice([
                "Tell me what happened today.",
                "How did your day unfold?",
                "What was the highlight of your day?",
                "What was the most interesting part of your day?"
                "Start wherever you want."
            ])

            ending = random.choice([
                "I'm here with you.",
                "We'll go through this together.",
                "Take your time, I'm listening.",
                "I'm not going anywhere."
         ])


        # ---------------- BEST FRIEND ----------------

        elif companion_type == "Best Friend":

            opening = "😊 Hey!"

            validation = "I'm glad you told me."

            curiosity = "Tell me everything."

            ending = "I'm listening ❤️"

        # ---------------- MENTOR ----------------

        elif companion_type == "Mentor":

            opening = "Let's slow down."

            validation = "Thank you for sharing."

            curiosity = "Help me understand your situation."

            ending = "We'll figure it out together."

        # ---------------- DEFAULT ----------------

        else:

            opening = "Hi."

            validation = "I'm listening."

            curiosity = "Tell me more."

            ending = "Take your time."

        return {

            "engine": "Companion Personality",

            "opening": opening,

            "validation": validation,

            "curiosity": curiosity,

            "ending": ending

        }