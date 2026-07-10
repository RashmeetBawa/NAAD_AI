print("========== START ==========")

from engines.behaviour_engine import BehaviourEngine
import time

print("Import successful")

engine = BehaviourEngine()

print("Engine created")

engine.record_message("Hello")
print("Recorded message 1")

time.sleep(2)

engine.record_message("Today was a very long day.")
print("Recorded message 2")

time.sleep(2)

engine.record_message("I'm okay.")
print("Recorded message 3")

result = engine.analyse()

print("Analysis complete")
print(result)

print("========== END ==========")