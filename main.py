"""Jarvis - Aditya's personal AI agent.

How it works:
1. It waits, off, until you say/type the wake word: hello
2. Then it turns ON and listens for commands.
3. Commands it knows in v1: time, system status / analyze, open youtube/google/github, exit

Run in text mode (always works):
    python main.py

Run in voice mode (needs a microphone + speech_recognition):
    python main.py --voice
"""
import sys

from jarvis.brain import think
from jarvis.config import WAKE_WORD
from jarvis.listener import listen_text, listen_voice
from jarvis.speaker import speak


def main() -> None:
    use_voice = "--voice" in sys.argv
    listen = listen_voice if use_voice else listen_text

    speak("I am off. Say 'hello' to turn me on.")
    while True:
        command = listen()
        if WAKE_WORD in command.lower():
            speak("Hello Aditya, Jarvis is here and ready to help.")
            break
        if command.lower() in ("exit", "quit"):
            return

    while True:
        command = listen()
        if not command:
            continue
        reply, should_exit = think(command)
        speak(reply)
        if should_exit:
            break


if __name__ == "__main__":
    main()
