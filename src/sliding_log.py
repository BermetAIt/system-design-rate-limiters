from collections import deque
from .base import RateLimiter

class SlidingWindowLogLimiter(RateLimiter):
    def __init__(self, limit: int, window_size: float):
        self.limit = limit
        self.window_size = window_size
        self.timestamps = deque()

    def allow_request(self) -> bool:
        now = self._get_current_time()
        window_start = now - self.window_size

        while self.timestamps and self.timestamps[0] < window_start:
            self.timestamps.popleft()

        if len(self.timestamps) < self.limit:
            self.timestamps.append(now)
            return True
        return False