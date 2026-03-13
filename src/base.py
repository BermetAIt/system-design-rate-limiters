import time
from abc import ABC, abstractmethod

class RateLimiter(ABC):
    @abstractmethod
    def allow_request(self) -> bool:
        pass

    def _get_current_time(self) -> float:
        return time.time()