"""Control simple, safe things on the system."""
import webbrowser

SITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "github": "https://github.com",
}


def open_site(command: str) -> str | None:
    for name, url in SITES.items():
        if name in command:
            webbrowser.open(url)
            return f"Opening {name}."
    return None
