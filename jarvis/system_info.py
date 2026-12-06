"""Analyze the system: time, platform, CPU, memory, disk."""
import platform
from datetime import datetime


def get_time() -> str:
    return datetime.now().strftime("It is %I:%M %p on %A, %d %B %Y.")


def analyze_system() -> str:
    parts = [
        f"System: {platform.system()} {platform.release()}",
        f"Machine: {platform.machine()}",
        f"Processor: {platform.processor() or 'unknown'}",
    ]
    try:
        import psutil

        parts.append(f"CPU usage: {psutil.cpu_percent(interval=0.5)}%")
        parts.append(f"Memory usage: {psutil.virtual_memory().percent}%")
        parts.append(f"Disk usage: {psutil.disk_usage('/').percent}%")
        battery = psutil.sensors_battery()
        if battery is not None:
            parts.append(f"Battery: {battery.percent}%")
    except Exception:
        parts.append("Install psutil for CPU, memory and disk details.")
    return " | ".join(parts)
