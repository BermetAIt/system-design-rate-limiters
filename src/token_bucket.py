from .base import RateLimiter

class TokenBucketLimiter(RateLimiter):
    def __init__(self, capacity: int, refill_rate: float):
        """
        :param capacity: Maximum number of tokens (bucket size)
        :param refill_rate: Number of tokens added per second
        """
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate
        self.last_refill_time = self._get_current_time()

    def allow_request(self) -> bool:
        now = self._get_current_time()
        time_passed = now - self.last_refill_time
        
        self.tokens = min(self.capacity, self.tokens + (time_passed * self.refill_rate))
        self.last_refill_time = now

        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False