from engines.memory_engine import MemoryEngine


class ConversationEngine:

    def __init__(self):

        self.history = []

        self.memory = MemoryEngine()

    def start(self, human):

        name = human.get(
            "identity",
            {}
        ).get(
            "name",
            "there"
        )

        relation = human.get(
            "companion_model",
            {}
        ).get(
            "relationship",
            "Companion"
        )

        if relation == "Friend":

            return f"Hey {name}! 😊 I'm really happy to see you. How are you feeling today?"

        elif relation == "Sister":

            return f"Hi {name}. ❤️ I'm here for you. Tell me, how has your day been?"

        elif relation == "Mentor":

            return f"Welcome back, {name}. 🌱 What would you like us to work on today?"

        return f"Hi {name}. 🤍 I'm here with you. How are you feeling today?"

    def receive(self, message):

        self.history.append(

            {
                "role": "user",
                "message": message
            }

        )

        self.memory.add_chat("user", message)

        self.memory.add_recent_memory(message)

        return message

    def respond(self, companion):

        reply = companion["response"]

        self.history.append(

            {
                "role": "naad",
                "message": reply
            }

        )

        self.memory.add_chat("naad", reply)

        return reply

    def get_history(self):

        return self.history