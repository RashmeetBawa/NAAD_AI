from engines.understanding_engine import UnderstandingEngine

from engines.memory_engine import MemoryEngine

memory = MemoryEngine()

voice = {

    "energy":"Low",

    "silence_ratio":0.95

}

behaviour = {

    "confidence":0.88,

    "findings":[

        "Short responses observed"

    ]

}

engine = UnderstandingEngine()

result = engine.analyse(

    voice,

    behaviour,

    memory.get_profile()

)

print(result)