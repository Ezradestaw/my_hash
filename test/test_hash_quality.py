import hashlib
import random
import string

from custom_hash.core import CustomHash
from custom_hash.utils import hamming_distance_bytes


def test_digest_size():
    h = CustomHash().digest(b"abc")
    assert len(h) == 32


def test_deterministic():
    c = CustomHash()
    assert c.hexdigest(b"same") == c.hexdigest(b"same")


def test_avalanche_effect_minimum():
    base = "avalanche-test-input"
    c = CustomHash()
    a = c.digest(base.encode())

    idx = random.randrange(len(base))
    flipped_char = chr((ord(base[idx]) ^ 1) % 127)
    candidate = base[:idx] + flipped_char + base[idx + 1 :]
    b = c.digest(candidate.encode())

    dist = hamming_distance_bytes(a, b)
    assert dist > 90


def test_collision_smoke_small_sample():
    c = CustomHash()
    seen = set()
    for _ in range(3000):
        s = "".join(random.choices(string.ascii_letters + string.digits, k=20)).encode()
        d = c.hexdigest(s)
        assert d not in seen
        seen.add(d)


def test_against_sha256_format_only():
    custom = CustomHash().hexdigest(b"hello")
    sha = hashlib.sha256(b"hello").hexdigest()
    assert len(custom) == len(sha) == 64
