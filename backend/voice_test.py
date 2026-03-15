from app.voice.listen import listen_command
from app.voice.speak import speak

while True:

    command = listen_command()

    if not command:
        continue

    print("Command:", command)

    if "hello" in command.lower():
        speak("Hello Vishal, how can I help you?")

    elif "stop" in command.lower():
        speak("Stopping voice test")
        break

    else:
        speak("I heard you say " + command)