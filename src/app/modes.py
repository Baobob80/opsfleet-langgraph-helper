from enum import Enum

class Mode(str, Enum):
    OFFLINE = "offline"
    ONLINE = "online"

def normalize_mode(value: str) -> Mode:
    value = (value or "").strip().lower()
    if value == Mode.OFFLINE.value:
        return Mode.OFFLINE
    if value == Mode.ONLINE.value:
        return Mode.ONLINE
    raise ValueError(f"Invalid mode: {value}. Use 'offline' or 'online'.")
