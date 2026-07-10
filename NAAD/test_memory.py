from engines.memory_engine import MemoryEngine

memory = MemoryEngine()

memory.add_recent_memory(
    "User said they are stressed about their startup."
)

memory.add_long_memory(
    "User prefers calm conversations over motivational speeches."
)

memory.add_chat(
    "user",
    "I feel overwhelmed today."
)

print("Memory Saved Successfully!")