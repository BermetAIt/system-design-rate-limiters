import time
import sys
import os

sys.path.insert(0, os.path.abspath('..'))

from src.token_bucket import TokenBucketLimiter
from src.fixed_window import FixedWindowLimiter
from src.sliding_log import SlidingWindowLogLimiter

def test_token_bucket():
    limiter = TokenBucketLimiter(capacity=5, refill_rate=1)

    for _ in range(5):
        assert limiter.allow_request() == True

    assert limiter.allow_request() == False
    print(" Token Bucket OK")

def test_fixed_window():
    limiter = FixedWindowLimiter(limit=3, window_size=2)
    
    for _ in range(3):
        assert limiter.allow_request() == True
    assert limiter.allow_request() == False
    
    time.sleep(2.1) 
    assert limiter.allow_request() == True
    print(" Fixed Window OK")

def test_sliding_log():
    limiter = SlidingWindowLogLimiter(limit=2, window_size=1)
    
    assert limiter.allow_request() == True
    assert limiter.allow_request() == True
    assert limiter.allow_request() == False
    
    time.sleep(1.1)
    assert limiter.allow_request() == True
    print(" Sliding Log OK")

if __name__ == "__main__":
    test_token_bucket()
    test_fixed_window()
    test_sliding_log()
    print("\n All tests passed!")