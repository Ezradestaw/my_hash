"""Educational custom hashing algorithm with 256-bit output."""
from __future__ import annotations

import math
from typing import List

from .utils import MASK32, ch, gamma0, gamma1, maj, sigma0, sigma1


class CustomHash:
    """Custom educational hash function (NOT cryptographically secure)."""

    BLOCK_SIZE = 64
    DIGEST_SIZE = 32
    ROUNDS = 16

    def __init__(self) -> None:
        self._h = self._initial_state()
        self._k = self._round_constants()

    @staticmethod
    def _initial_state() -> List[int]:
        frac = [
            0x6A09E667,
            0xBB67AE85,
            0x3C6EF372,
            0xA54FF53A,
            0x510E527F,
            0x9B05688C,
            0x1F83D9AB,
            0x5BE0CD19,
        ]
        return frac[:]

    @staticmethod
    def _round_constants() -> List[int]:
        # cube roots of first primes, fractional part * 2^32
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
        out = []
        for p in primes:
            root = p ** (1.0 / 3.0)
            frac = root - math.floor(root)
            out.append(int(frac * (2**32)) & MASK32)
        return out

    @staticmethod
    def _pad(data: bytes) -> bytes:
        bit_len = len(data) * 8
        padded = data + b"\x80"
        while (len(padded) + 8) % 64 != 0:
            padded += b"\x00"
        padded += bit_len.to_bytes(8, "big")
        return padded

    def _compress(self, block: bytes) -> None:
        w = [int.from_bytes(block[i : i + 4], "big") for i in range(0, 64, 4)]
        for i in range(16, 32):
            w.append((gamma1(w[i - 2]) + w[i - 7] + gamma0(w[i - 15]) + w[i - 16]) & MASK32)

        a, b, c, d, e, f, g, h = self._h
        for i in range(self.ROUNDS):
            t1 = (h + sigma1(e) + ch(e, f, g) + self._k[i] + w[i]) & MASK32
            t2 = (sigma0(a) + maj(a, b, c) + (w[i + 16] ^ self._k[i])) & MASK32
            h, g, f, e, d, c, b, a = (
                g,
                f,
                e,
                (d + t1) & MASK32,
                c,
                b,
                a,
                (t1 + t2) & MASK32,
            )

        self._h = [
            (self._h[0] + a) & MASK32,
            (self._h[1] + b) & MASK32,
            (self._h[2] + c) & MASK32,
            (self._h[3] + d) & MASK32,
            (self._h[4] + e) & MASK32,
            (self._h[5] + f) & MASK32,
            (self._h[6] + g) & MASK32,
            (self._h[7] + h) & MASK32,
        ]

    def digest(self, data: bytes) -> bytes:
        self._h = self._initial_state()
        for i in range(0, len(self._pad(data)), 64):
            self._compress(self._pad(data)[i : i + 64])
        return b"".join(x.to_bytes(4, "big") for x in self._h)

    def hexdigest(self, data: bytes) -> str:
        return self.digest(data).hex()
