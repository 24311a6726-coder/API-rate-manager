
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.algorithms import (
    FixedWindowCounter,
    SlidingWindowCounter,
    TokenBucket
)

LIMIT = 25
WINDOW = 10

# 50 requests clustered around the window boundary
timestamps = [9.0] * 25 + [10.0] * 25


def run_benchmark(name, manager):
    allowed = 0
    blocked = 0

    for timestamp in timestamps:
        if manager.allow_request("benchmark_user", timestamp):
            allowed += 1
        else:
            blocked += 1

    print("\nAlgorithm:", name)
    print("Total requests:", len(timestamps))
    print("Allowed:", allowed)
    print("Blocked:", blocked)
    print("Limit:", LIMIT)

    return allowed, blocked


def main():

    print("=" * 45)
    print("       API RATE MANAGER BENCHMARK")
    print("=" * 45)

    fixed = FixedWindowCounter(LIMIT, WINDOW)

    sliding = SlidingWindowCounter(LIMIT, WINDOW)

    token = TokenBucket(
        capacity=LIMIT,
        refill_rate=0
    )

    fixed_allowed, fixed_blocked = run_benchmark(
        "Fixed Window Counter", fixed
    )

    sliding_allowed, sliding_blocked = run_benchmark(
        "Sliding Window Counter", sliding
    )

    token_allowed, token_blocked = run_benchmark(
        "Token Bucket", token
    )

    print("\n" + "=" * 45)
    print("          FINAL COMPARISON")
    print("=" * 45)

    print("Fixed Window Allowed:", fixed_allowed)
    print("Sliding Window Allowed:", sliding_allowed)
    print("Token Bucket Allowed:", token_allowed)

    excess = max(0, fixed_allowed - LIMIT)

    print("\nFixed Window Excess Requests:", excess)

    if sliding_allowed > 0:
        improvement = (
            (fixed_allowed - sliding_allowed)
            / fixed_allowed
        ) * 100

        print(
            "Sliding Window Reduction:",
            round(improvement, 2), "%"
        )

    if token_allowed > 0:
        improvement = (
            (fixed_allowed - token_allowed)
            / fixed_allowed
        ) * 100

        print(
            "Token Bucket Reduction:",
            round(improvement, 2), "%"
        )

    print("=" * 45)


if __name__ == "__main__":
    main()
