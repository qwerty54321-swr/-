import time
from collections import defaultdict, deque


class RateLimiter:
    def __init__(self, rps: int = 10):
        self.rps = rps
        self.events: dict[int, deque[float]] = defaultdict(deque)

    def allow(self, user_id: int) -> bool:
        now = time.monotonic()
        q = self.events[user_id]
        while q and now - q[0] > 1.0:
            q.popleft()
        if len(q) >= self.rps:
            return False
        q.append(now)
        return True
