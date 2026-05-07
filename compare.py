#!/usr/bin/env python3
"""Compare CustomHash timing and output to SHA-256."""
import argparse
import hashlib
import timeit

from custom_hash.core import CustomHash


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("message", default="hello world", nargs="?")
    parser.add_argument("--loops", type=int, default=10000)
    args = parser.parse_args()

    data = args.message.encode()
    custom = CustomHash()

    custom_hex = custom.hexdigest(data)
    sha_hex = hashlib.sha256(data).hexdigest()

    custom_time = timeit.timeit(lambda: custom.hexdigest(data), number=args.loops)
    sha_time = timeit.timeit(lambda: hashlib.sha256(data).hexdigest(), number=args.loops)

    print(f"Input: {args.message!r}")
    print(f"CustomHash-256: {custom_hex}")
    print(f"SHA-256      : {sha_hex}")
    print(f"\nTiming over {args.loops} loops:")
    print(f"CustomHash-256: {custom_time:.6f}s")
    print(f"SHA-256      : {sha_time:.6f}s")


if __name__ == "__main__":
    main()
