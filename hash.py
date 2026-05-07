#!/usr/bin/env python3
"""CLI for CustomHash."""
import argparse

from custom_hash.core import CustomHash


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute CustomHash-256")
    parser.add_argument("message", help="message to hash")
    args = parser.parse_args()

    hasher = CustomHash()
    print(hasher.hexdigest(args.message.encode("utf-8")))


if __name__ == "__main__":
    main()
