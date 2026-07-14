from engines.voice_engine import VoiceEngine
from engines.speech_to_text_engine import SpeechToTextEngine

voice = VoiceEngine()
stt = SpeechToTextEngine()

audio = voice.listen()

text = stt.transcribe(audio)

print(text)