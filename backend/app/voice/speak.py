import pyttsx3
import threading

engine = pyttsx3.init()
voices = engine.getProperty("voices")

for voice in voices:
    if "zira" in voice.name.lower():
        engine.setProperty("voice", voice.id)
        break

engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)

_engine_lock = threading.Lock()

def speak(text: str):
    if not text:
        return

    with _engine_lock:
        engine.say(text)
        engine.runAndWait()

def speak_async(text: str):
    thread = threading.Thread(target=speak, args=(text,), daemon=True)
    thread.start()