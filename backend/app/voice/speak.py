import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")

for voice in voices:
    if "zira" in voice.name.lower():
        engine.setProperty("voice", voice.id)
        break

engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)

def speak(text: str):
    if not text:
        return
    engine.say(text)
    engine.runAndWait()