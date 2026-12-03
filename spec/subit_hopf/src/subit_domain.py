"""SUBIT-64 discrete domain, Gray ordering, and Lee/Hamming metrics."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

# Gray ordering specified in SUBIT-HOPF v0.2 Section 3.2:
# 00 -> 0, 10 -> 1, 11 -> 2, 01 -> 3
GRAY_BITS_TO_Z4: Dict[str, int] = {
    "00": 0,
    "10": 1,
    "11": 2,
    "01": 3,
}

Z4_TO_GRAY_BITS: Dict[int, str] = {v: k for k, v in GRAY_BITS_TO_Z4.items()}


@dataclass(frozen=True, order=True)
class SubitState:
    """Discrete state s = (w, p, t) in Z_4 x Z_4 x Z_4."""

    w: int
    p: int
    t: int

    def __post_init__(self) -> None:
        for name, val in (("w", self.w), ("p", self.p), ("t", self.t)):
            if not isinstance(val, int) or not (0 <= val <= 3):
                raise ValueError(f"Coordinate {name} must be in Z_4 {{0,1,2,3}}, got {val!r}")

    @property
    def bits(self) -> str:
        """Return 6-bit Gray-encoded string w_bits + p_bits + t_bits."""
        return f"{Z4_TO_GRAY_BITS[self.w]}{Z4_TO_GRAY_BITS[self.p]}{Z4_TO_GRAY_BITS[self.t]}"

    @classmethod
    def from_bits(cls, bitstr: str) -> "SubitState":
        """Construct SubitState from a 6-bit Gray string."""
        if len(bitstr) != 6 or any(c not in "01" for c in bitstr):
            raise ValueError(f"Expected 6-bit binary string, got {bitstr!r}")
        return cls(
            w=GRAY_BITS_TO_Z4[bitstr[0:2]],
            p=GRAY_BITS_TO_Z4[bitstr[2:4]],
            t=GRAY_BITS_TO_Z4[bitstr[4:6]],
        )

    def as_tuple(self) -> Tuple[int, int, int]:
        return (self.w, self.p, self.t)


def all_subit_states() -> List[SubitState]:
    """Generate all 64 states of D = Z_4 x Z_4 x Z_4 in canonical order."""
    return [SubitState(w, p, t) for w in range(4) for p in range(4) for t in range(4)]


def z4_lee_distance(a: int, b: int) -> int:
    """Cyclic Lee distance on Z_4: min(|a-b|, 4-|a-b|)."""
    diff = abs(a - b) % 4
    return min(diff, 4 - diff)


def subit_lee_distance(s1: SubitState, s2: SubitState) -> int:
    """Sum of cyclic Lee distances across (w, p, t) in Z_4^3."""
    return (
        z4_lee_distance(s1.w, s2.w)
        + z4_lee_distance(s1.p, s2.p)
        + z4_lee_distance(s1.t, s2.t)
    )


def subit_hamming_bits_distance(s1: SubitState, s2: SubitState) -> int:
    """6-bit Hamming distance between Gray encodings (equals Lee distance on Z_4^3)."""
    return sum(c1 != c2 for c1, c2 in zip(s1.bits, s2.bits))


def verify_gray_isometry(states: Iterable[SubitState] | None = None) -> bool:
    """Verify that 6-bit Gray Hamming distance equals Z_4^3 Lee distance for all pairs."""
    pts = list(states) if states is not None else all_subit_states()
    for s1 in pts:
        for s2 in pts:
            if subit_lee_distance(s1, s2) != subit_hamming_bits_distance(s1, s2):
                return False
    return True
