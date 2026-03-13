# Rate Limiting Algorithms Implementation

This repository contains implementations of classic Rate Limiting algorithms in Python. 
*Note: While often grouped with caching in system design, these are technically Rate Limiting algorithms.*

## Algorithms Implemented

1. **Token Bucket**
   - **Logic:** Requests consume tokens. Tokens refill at a constant rate.
   - **Pros:** Allows traffic bursts.
   - **Use Case:** API Gateways.

2. **Leaking Bucket**
   - **Logic:** Requests enter a queue. The queue processes at a constant rate.
   - **Pros:** Smooths out traffic spikes.
   - **Cons:** Does not allow bursts.

3. **Fixed Window Counter**
   - **Logic:** Time is divided into fixed windows. Counter resets every window.
   - **Pros:** Simple, memory efficient.
   - **Cons:** Boundary issues (2x traffic possible at window edges).

4. **Sliding Window Log**
   - **Logic:** Stores a timestamp for every request.
   - **Pros:** Precise control.
   - **Cons:** High memory usage.

5. **Sliding Window Counter**
   - **Logic:** Hybrid of Fixed Window and Sliding Log. Uses weighted average of current and previous windows.
   - **Pros:** Better precision than Fixed Window, less memory than Log.

## Usage

1. **Install Dependencies** (None required for base Python)
2. **Run Tests**
   ```bash
   cd tests
   python test_algorithms.py
