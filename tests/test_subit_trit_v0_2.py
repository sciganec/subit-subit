#!/usr/bin/env python3
"""Exhaustive reference verifier for SUBIT-TRIT v0.2.0.

Run:
    python tests/test_subit_trit_v0_2.py

Uses only the Python standard library. This is a reference implementation of
the normative cyclic model, not a claim about physical or logical semantics.
"""

from collections import Counter
from itertools import product
import unittest

# Cycle indices: T=10, B=11, F=01, N=00.
LOCAL_BITS = (0b10, 0b11, 0b01, 0b00)
DIRECTIONS = (-1, 0, 1)  # −, 0, + as cycle displacements modulo 4
STATES = tuple(product(range(4), repeat=3))
VECTORS = tuple(product(DIRECTIONS, repeat=3))


def step_local(q: int, direction: int) -> int:
    """Apply one primitive cyclic transition to a local state index."""
    if q not in range(4) or direction not in DIRECTIONS:
        raise ValueError("invalid local state or direction")
    return (q + direction) % 4


def step(state: tuple[int, int, int],
         vector: tuple[int, int, int]) -> tuple[int, int, int]:
    """Apply one synchronous transition vector componentwise."""
    return tuple(step_local(q, d) for q, d in zip(state, vector))


def trajectory(initial: tuple[int, int, int],
               first: tuple[int, int, int],
               second: tuple[int, int, int]):
    """Return (initial, intermediate, final) for an ordered two-round path."""
    middle = step(initial, first)
    final = step(middle, second)
    return initial, middle, final


def changed_coordinates(a: tuple[int, int, int],
                        b: tuple[int, int, int]) -> int:
    return sum(x != y for x, y in zip(a, b))


class TestSubitTritV020(unittest.TestCase):
    def test_local_cycle_and_inverse(self):
        for q in range(4):
            self.assertEqual(step_local(step_local(q, 1), -1), q)
            self.assertEqual(step_local(step_local(q, -1), 1), q)
            self.assertEqual(step_local(step_local(q, 1), 1), (q + 2) % 4)
            self.assertEqual(step_local(step_local(q, -1), -1), (q + 2) % 4)
            self.assertEqual(step_local(q, 0), q)
            forward = q
            backward = q
            for _ in range(4):
                forward = step_local(forward, 1)
                backward = step_local(backward, -1)
            self.assertEqual(forward, q)
            self.assertEqual(backward, q)

    def test_cardinalities(self):
        self.assertEqual(len(STATES), 64)
        self.assertEqual(len(VECTORS), 27)
        self.assertEqual(len(STATES) * len(VECTORS) ** 2, 46_656)

    def test_every_configuration_is_enumerated(self):
        configurations = (
            (initial, first, second)
            for initial in STATES
            for first in VECTORS
            for second in VECTORS
        )
        self.assertEqual(sum(1 for _ in configurations), 46_656)

    def test_endpoint_pair_count_and_multiplicity(self):
        multiplicities = Counter()
        for initial in STATES:
            for first in VECTORS:
                for second in VECTORS:
                    _, _, final = trajectory(initial, first, second)
                    multiplicities[(initial, final)] += 1

        self.assertEqual(len(multiplicities), 4_096)
        self.assertEqual(sum(multiplicities.values()), 46_656)

        for (initial, final), actual in multiplicities.items():
            k = changed_coordinates(initial, final)
            expected = (3 ** (3 - k)) * (2 ** k)
            self.assertEqual(actual, expected)

    def test_multiplicity_distribution_for_each_initial_state(self):
        expected_by_k = {0: 27, 1: 18, 2: 12, 3: 8}
        for initial in STATES:
            counts = Counter()
            for first in VECTORS:
                for second in VECTORS:
                    _, _, final = trajectory(initial, first, second)
                    counts[changed_coordinates(initial, final)] += 1

            # There are C(3,k)*3^k endpoint states at Hamming-coordinate
            # distance k in the four-state local cycle product.
            for k, per_pair in expected_by_k.items():
                endpoint_count = comb(3, k) * (3 ** k)
                self.assertEqual(counts[k], endpoint_count * per_pair)
            self.assertEqual(sum(counts.values()), 729)

    def test_distinct_routes_can_share_endpoints(self):
        start = (0, 0, 0)  # T,T,T
        route_a = trajectory(start, (1, 0, 0), (1, 0, 0))
        route_b = trajectory(start, (-1, 0, 0), (-1, 0, 0))
        self.assertEqual(route_a[0], route_b[0])
        self.assertEqual(route_a[2], route_b[2])
        self.assertNotEqual(route_a[1], route_b[1])
        self.assertNotEqual((1, 0, 0, 1, 0, 0),
                            (-1, 0, 0, -1, 0, 0))

    def test_round_trip_state_bits(self):
        # The cycle index mapping is bijective with the canonical local pairs.
        self.assertEqual(tuple(LOCAL_BITS[i] for i in range(4)),
                         (0b10, 0b11, 0b01, 0b00))
        self.assertEqual(len(set(LOCAL_BITS)), 4)


def comb(n: int, r: int) -> int:
    if r < 0 or r > n:
        return 0
    result = 1
    for i in range(1, r + 1):
        result = result * (n - i + 1) // i
    return result


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestSubitTritV020)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if result.wasSuccessful():
        print("\nPASS: SUBIT-TRIT v0.2.0 exhaustive reference checks")
        print("Configurations: 46,656")
        print("Ordered endpoint pairs: 4,096")
        print("Multiplicity per pair: 8, 12, 18, or 27")
    raise SystemExit(not result.wasSuccessful())
