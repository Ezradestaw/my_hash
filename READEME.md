# CustomHash-256 (Educational)

CustomHash-256 is a **teaching-focused** hashing algorithm implemented in Python with a fixed 256-bit output. It demonstrates common hash design components (padding, block compression, internal state, round constants, bitwise mixing), but it is **not suitable for real security use**.

## Features
- 256-bit output (32 bytes, 64 hex chars)
- 512-bit block processing
- SHA-style padding (`1` bit + zeros + 64-bit length)
- 8-word (32-bit each) internal state
- 16 compression rounds using:
  - XOR / AND / OR-like boolean functions
  - right rotations and shifts
  - message schedule expansion
  - round constants derived from prime cube roots
- CLI hashing command
- Avalanche and collision smoke tests
- Benchmark and comparison vs `hashlib.sha256`

## Project structure
- `custom_hash/core.py` - core `CustomHash` algorithm
- `custom_hash/utils.py` - bit operations and helpers
- `tests/test_hash_quality.py` - avalanche/collision/basic tests
- `hash.py` - CLI: `python hash.py "hello world"`
- `compare.py` - output + timing comparison against SHA-256
- `benchmark.py` - micro-benchmark script

## Usage

```bash
python hash.py "hello world"
python compare.py "hello world" --loops 10000
python benchmark.py
```

## Design choices
1. **Fixed size digest**: 8 x 32-bit state words => 256-bit result.
2. **Padding**: mirrors Merkle–Damgård style length-strengthening used by SHA-family.
3. **Compression rounds**: 16 rounds to satisfy multi-round requirement and improve diffusion.
4. **Round constants**: fractional parts of cube roots of primes (deterministic, non-trivial constants).
5. **Bitwise non-linearity**: `ch`, `maj`, rotates/shifts for mixing and avalanche behavior.

## Why this is NOT secure like SHA-2 / SHA-3
- No public cryptanalysis or security proof.
- Too few rounds and simplistic schedule compared to vetted standards.
- Susceptible to unknown structural weaknesses.
- Implemented for readability rather than constant-time/side-channel hardening.
- Collision resistance claims here are only **empirical smoke checks**, not formal guarantees.

Use SHA-256/SHA-3/BLAKE2/BLAKE3 in production.

## Running tests

```bash
python -m pytest -q
```

## License
MIT (see `LICENSE`).
