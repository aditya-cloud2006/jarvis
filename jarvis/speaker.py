"""Speak text out loud if pyttsx3 is installed, otherwise just print it."""


def speak(text: str) -> None:
    print(f"Jarvis: {text}")
    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception:
        # Voice is optional. Text mode always works.
        pass
