# Jarvis — Aditya's AI Agent (v1)

Goal: an agent like Spider-Man's system — it talks to Aditya, analyzes
everything, helps control the system, does his work, and turns ON when
he says **"hello"**.

## v1 structure

- `main.py` — starts Jarvis, waits for the wake word "hello", then listens
- `jarvis/listener.py` — takes input (text always, voice if installed)
- `jarvis/speaker.py` — replies (voice if pyttsx3 is installed, otherwise text)
- `jarvis/brain.py` — decides what a command means
- `jarvis/system_info.py` — analyzes time, system, CPU, memory, disk, battery
- `jarvis/system_control.py` — opens YouTube, Google, GitHub
- `jarvis/config.py` — wake word, agent name, user name

## Run it

```bash
python main.py          # text mode
python main.py --voice  # voice mode (needs microphone)
```

Try: `hello` → then `time`, `analyze system`, `open github`, `exit`

## Next steps (v2)

- [ ] Add an AI brain (LLM) so Jarvis can answer any question
- [ ] Add more system control (open apps, files)
- [ ] Add tasks / reminders / work automation
