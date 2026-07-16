import json
import os
from datetime import datetime


class MemoryEngine:

    def __init__(self):

        self.profile = "data/user/profile.json"

        self.long_memory = "data/memories/long_term.json"

        self.recent_memory = "data/memories/recent.json"

        self.chat_history = "data/conversations/chat_history.json"

    # -------------------------------------------------

    def load(self, file):

        if not os.path.exists(file):

            return {}

        with open(file, "r") as f:

            try:
                return json.load(f)

            except:
                return {}

    # -------------------------------------------------

    def save(self, file, data):

        os.makedirs(os.path.dirname(file), exist_ok=True)

        with open(file, "w") as f:

            json.dump(data, f, indent=4)

    # -------------------------------------------------

    def get_profile(self):

        return self.load(self.profile)

    # -------------------------------------------------

    def update_profile(self, profile):

        self.save(self.profile, profile)

    # -------------------------------------------------

    def add_recent_memory(self, text):

        memory = self.load(self.recent_memory)

        if "items" not in memory:

            memory["items"] = []

        memory["items"].append(text)

        self.save(self.recent_memory, memory)

    # -------------------------------------------------

    def add_long_memory(self, text):

        memory = self.load(self.long_memory)

        if "items" not in memory:

            memory["items"] = []

        memory["items"].append(text)

        self.save(self.long_memory, memory)

    # -------------------------------------------------

    def add_chat(self, role, message):

        chat = self.load(self.chat_history)

        if "conversation" not in chat:

            chat["conversation"] = []

        chat["conversation"].append(

            {
                "role": role,
                "message": message
            }

        )

        self.save(self.chat_history, chat)

    # -------------------------------------------------

    def save_conversation(

        self,

        user,

        naad,

        emotion="Unknown",

        topic="General"

    ):

        chat = self.load(self.chat_history)

        if "conversation" not in chat:

            chat["conversation"] = []

        timestamp = str(datetime.now())

        chat["conversation"].append(

            {

                "timestamp": timestamp,

                "user": user,

                "naad": naad,

                "emotion": emotion,

                "topic": topic

            }

        )

        self.save(

            self.chat_history,

            chat

        )

    # -------------------------------------------------

    def analyse(self):

        profile = self.get_profile()

        recent = self.load(self.recent_memory)

        long_term = self.load(self.long_memory)

        chat = self.load(self.chat_history)

        return {

            "engine": "Memory",

            "profile_loaded": bool(profile),

            "recent_memories": len(
                recent.get("items", [])
            ),

            "long_term_memories": len(
                long_term.get("items", [])
            ),

            "conversation_count": len(
                chat.get("conversation", [])
            )

        }

# import json
# import os


# class MemoryEngine:

#     def __init__(self):

#         self.profile = "data/user/profile.json"

#         self.long_memory = "data/memories/long_term.json"

#         self.recent_memory = "data/memories/recent.json"

#         self.chat_history = "data/conversations/chat_history.json"

#     # ------------------------

#     def load(self, file):

#         if not os.path.exists(file):

#             return {}

#         with open(file, "r") as f:

#             try:

#                 return json.load(f)

#             except:

#                 return {}

#     # ------------------------

#     def save(self, file, data):

#         with open(file, "w") as f:

#             json.dump(data, f, indent=4)

#     # ------------------------

#     def get_profile(self):

#         return self.load(self.profile)

#     # ------------------------

#     def update_profile(self, profile):

#         self.save(self.profile, profile)

#     # ------------------------

#     def add_recent_memory(self, text):

#         memory = self.load(self.recent_memory)

#         if "items" not in memory:

#             memory["items"] = []

#         memory["items"].append(text)

#         self.save(self.recent_memory, memory)

#     # ------------------------

#     def add_long_memory(self, text):

#         memory = self.load(self.long_memory)

#         if "items" not in memory:

#             memory["items"] = []

#         memory["items"].append(text)

#         self.save(self.long_memory, memory)

#     # ------------------------

#     def add_chat(self, role, message):

#         chat = self.load(self.chat_history)

#         if "conversation" not in chat:

#             chat["conversation"] = []

#         chat["conversation"].append(

#             {

#                 "role": role,

#                 "message": message

#             }

#         )

#         self.save(self.chat_history, chat)
#             # ------------------------

#     def analyse(self):

#         profile = self.get_profile()

#         recent = self.load(self.recent_memory)

#         long_term = self.load(self.long_memory)

#         chat = self.load(self.chat_history)

#         return {

#             "engine": "Memory",

#             "profile_loaded": bool(profile),

#             "recent_memories": len(recent.get("items", [])),

#             "long_term_memories": len(long_term.get("items", [])),

#             "conversation_count": len(chat.get("conversation", []))

#         }