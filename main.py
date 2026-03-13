from src.token_bucket import TokenBucketLimiter
from src.fixed_window import FixedWindowLimiter
import time

def demo():
    print("Demo Token Bucket ")
    limiter = TokenBucketLimiter(capacity=5, refill_rate=1)
    
    for i in range(7):
        if limiter.allow_request():
            print(f"Request {i+1}: Allowed ")
        else:
            print(f"Request {i+1}: Denied ")
        time.sleep(0.2)

    print("\n Demo Fixed Window  ")
    limiter_fw = FixedWindowLimiter(limit=3, window_size=2)
    
    for i in range(5):
        if limiter_fw.allow_request():
            print(f"Request {i+1}: Allowed ")
        else:
            print(f"Request {i+1}: Denied ")
        time.sleep(0.5)

if __name__ == "__main__":
    demo()