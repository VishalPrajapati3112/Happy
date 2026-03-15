import speech_recognition as sr

recognizer = sr.Recognizer()

def listen_command():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.8)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)

        text = recognizer.recognize_google(audio)
        return True, text

    except sr.WaitTimeoutError:
        return False, "Listening timed out"

    except sr.UnknownValueError:
        return False, "Sorry, I could not understand"

    except sr.RequestError:
        return False, "Speech service unavailable"

    except Exception as e:
        return False, f"Voice error: {str(e)}"