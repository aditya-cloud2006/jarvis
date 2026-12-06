"""Listen for input. Text mode always works; voice mode is optional."""


def listen_text() -> str:
    try:
        return input("You: ").strip()
    except EOFError:
        return "exit"


def listen_voice() -> str:
    """Use the microphone if speech_recognition is installed."""
    try:
        import speech_recognition as sr

        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source, timeout=5)
        return recognizer.recognize_google(audio)
    except Exception:
        return listen_text()
