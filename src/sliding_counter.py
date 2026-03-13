from .base import RateLimiter

class SlidingWindowCounterLimiter(RateLimiter):
    def __init__(self, limit: int, window_size: float):
        self.limit = limit
        self.window_size = window_size
        self.current_window_count = 0
        self.previous_window_count = 0
        self.current_window_start = self._get_current_time()

    def allow_request(self) -> bool:
        now = self._get_current_time()
        
        # Check if we moved to a new window
        if now - self.current_window_start >= self.window_size:
            windows_passed = int((now - self.current_window_start) / self.window_size)
            if windows_passed == 1:
                self.previous_window_count = self.current_window_count
            else:
                self.previous_window_count = 0
            
            self.current_window_count = 0
            self.current_window_start = now - (now % self.window_size)

        # Calculate weighted count
        elapsed_in_window = now - self.current_window_start
        weight = 1 - (elapsed_in_window / self.window_size)
        
        estimated_count = (self.previous_window_count * weight) + self.current_window_count

        if estimated_count < self.limit:
            self.current_window_count += 1
            return True
        return False