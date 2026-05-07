"""Micro benchmark for CustomHash vs SHA-256."""
import hashlib
import time

from custom_hash.core import CustomHash


def run_benchmark(iterations: int = 50000) -> None:
    data = b"benchmark message" * 4
    custom = CustomHash()

    start = time.perf_counter()
    for _ in range(iterations):
        custom.digest(data)
    custom_elapsed = time.perf_counter() - start

    start = time.perf_counter()
    for _ in range(iterations):
        hashlib.sha256(data).digest()
    sha_elapsed = time.perf_counter() - start

    print(f"Iterations: {iterations}")
    print(f"CustomHash-256: {custom_elapsed:.6f}s")
    print(f"SHA-256      : {sha_elapsed:.6f}s")
    print(f"Relative slowdown (custom/sha): {custom_elapsed / sha_elapsed:.2f}x")


if __name__ == "__main__":
    run_benchmark()
