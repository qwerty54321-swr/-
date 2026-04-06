import time


class TTLCache:
    def __init__(self):
        self.data: dict[str, tuple[float, str]] = {}

    def get(self, key: str) -> str | None:
        item = self.data.get(key)
        if not item:
            return None
        exp, val = item
        if exp < time.time():
            self.data.pop(key, None)
            return None
        return val

    def set(self, key: str, value: str, ttl: int = 60) -> None:
        self.data[key] = (time.time() + ttl, value)
