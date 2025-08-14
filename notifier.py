from __future__ import annotations
from plyer import notification

def notify(title: str, message: str):
    try:
        notification.notify(title=title, message=message, timeout=10)
    except Exception:
        print(f"[NOTIFY] {title}: {message}")
