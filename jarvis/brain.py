"""The brain: decides what to do for a command."""
from . import system_control, system_info
from .config import USER_NAME


def think(command: str) -> tuple[str, bool]:
    """Return (reply, should_exit)."""
    text = command.lower().strip()

    if text in ("exit", "quit", "bye", "goodbye", "stop"):
        return f"Goodbye, {USER_NAME}.", True

    if "time" in text or "date" in text:
        return system_info.get_time(), False

    if "system" in text or "analyze" in text or "analyse" in text or "status" in text:
        return system_info.analyze_system(), False

    if "open" in text:
        result = system_control.open_site(text)
        if result:
            return result, False
        return "I don't know that site yet. I can open YouTube, Google, or GitHub.", False

    if "your name" in text:
        return "My name is Jarvis. I am your personal AI agent.", False

    if "hello" in text or "hi" in text:
        return f"Hello {USER_NAME}, Jarvis is here and ready to help.", False

    return "I heard you, but I don't know that command yet. We will teach me step by step.", False
