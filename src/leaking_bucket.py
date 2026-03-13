from collections import deque
from .base import RateLimiter

class LeakingBucketLimiter(RateLimiter):
    def __init__(self, capacity: int, leak_rate: float):
        """
        :param capacity: Maximum queue size
        :param leak_rate: Number of requests processed per second
        """
        self.capacity = capacity
        self.leak_rate = leak_rate
        self.queue = deque()
        self.last_leak_time = self._get_current_time()

    def _leak(self):
        now = self._get_current_time()
        time_passed = now - self.last_leak_time
        leaks_count = int(time_passed * self.leak_rate)
        
        if leaks_count > 0:
            for _ in range(min(leaks_count, len(self.queue))):
                self.queue.popleft()
            self.last_leak_time = now

    def allow_request(self) -> bool:
        self._leak()
        if len(self.queue) < self.capacity:
            self.queue.append(self._get_current_time())
            return True
        return False