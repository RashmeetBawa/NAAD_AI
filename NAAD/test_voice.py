from engines.behaviour_engine import BehaviourEngine
import time

print("Starting Behaviour Test...")

engine = BehaviourEngine()

engine.record_message("Hello")

time.sleep(3)

engine.record_message("Today was a very long day and I feel tired.")

time.sleep(5)

engine.record_message("I'm okay.")

result = engine.analyse()

print(result)