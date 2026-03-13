from .base import RateLimiter

class FixedWindowLimiter(RateLimiter):
    def __init__(self, limit: int, window_size: float):
        """
        :param limit: Maximum requests per window
        :param window_size: Duration of the window in seconds
        """
        self.limit = limit
        self.window_size = window_size
        self.current_count = 0
        self.window_start = self._get_current_time()

    def allow_request(self) -> bool:
        now = self._get_current_time()
        if now - self.window_start >= self.window_size:
            self.window_start = now
            self.current_count = 0

        if self.current_count < self.limit:
            self.current_count += 1
            return True
        return False