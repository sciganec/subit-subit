"""Tests for canonical Pancharatnam U(1) connection and SUBIT-ALT equivariant maps (HF-Q04)."""

from __future__ import annotations

import cmath
import math
import random
import sys
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from canonical_connection import (
    build_pancharatnam_connection,
    count_delta_z4_equivariant_linear_maps,
    induced_z4_fiber_shift,
    lift_and_holonomy,
)
from fiber_equivalence import gauge_transform, quotient_coords
from subit_domain import SubitState

TOL = 1e-9


class TestCanonicalConnection(unittest.TestCase):
    def test_pancharatnam_gauge_invariance(self) -> None:
        """Closed-loop holonomy is strictly invariant under arbitrary Delta Z_4 lifts."""
        conn = build_pancharatnam_connection(tol=TOL)
        rng = random.Random(42)

        for w in range(4):
            for d in range(4):
                plaquette = [
                    (w, d),
                    ((w + 1) % 4, d),
                    ((w + 1) % 4, (d + 1) % 4),
                    (w, (d + 1) % 4),
                    (w, d),
                ]
                hol_section = conn.holonomy(plaquette)
                self.assertAlmostEqual(abs(hol_section), 1.0, delta=TOL)

                # Compare with random Delta Z_4 shifts at every vertex
                shifts = [rng.randrange(4) for _ in range(len(plaquette))]
                hol_lifted = lift_and_holonomy(plaquette, shifts)
                self.assertAlmostEqual(abs(hol_section - hol_lifted), 0.0, delta=TOL)

    def test_pancharatnam_nontrivial_curvature(self) -> None:
        """Verify that elementary (w, d) plaquettes acquire nontrivial curvature."""
        conn = build_pancharatnam_connection(tol=TOL)
        curvatures = []
        for w in range(4):
            plaquette = [
                (w, 0),
                ((w + 1) % 4, 0),
                ((w + 1) % 4, 1),
                (w, 1),
                (w, 0),
            ]
            angle = conn.cycle_curvature_angle(plaquette)
            curvatures.append(angle)
        # At least one plaquette must have nonzero curvature
        self.assertTrue(any(abs(a) > 1e-3 for a in curvatures))

    def test_delta_z4_equivariant_linear_maps(self) -> None:
        """Count Delta Z_4-equivariant 3x3 matrices over Z_4 and verify induced fiber shift."""
        counts = count_delta_z4_equivariant_linear_maps()
        # 4^6 = 4096 total equivariant matrices
        self.assertEqual(counts["total_equivariant"], 4096)
        self.assertGreater(counts["invertible_equivariant"], 0)

        # Example invertible equivariant matrix:
        # w' = w + p - t (mod 4), p' = w + p, t' = w + t (mod 4)
        # Check M*(0,1,1)^T = (0, 1, 1)^T
        mat = (
            (1, 1, 3),
            (1, 1, 0),
            (1, 0, 1),
        )
        for w in range(4):
            for d in range(4):
                target, phase = induced_z4_fiber_shift(mat, (w, d))
                # Verify independence of Delta Z_4 gauge shift k on input
                for k in range(4):
                    s_shifted = gauge_transform(SubitState(w, 0, d), k)
                    w_out = (mat[0][0] * s_shifted.w + mat[0][1] * s_shifted.p + mat[0][2] * s_shifted.t) % 4
                    p_out = (mat[1][0] * s_shifted.w + mat[1][1] * s_shifted.p + mat[1][2] * s_shifted.t) % 4
                    t_out = (mat[2][0] * s_shifted.w + mat[2][1] * s_shifted.p + mat[2][2] * s_shifted.t) % 4
                    self.assertEqual(quotient_coords(SubitState(w_out, p_out, t_out)), target)
                    # Induced shift p_out - k == p_out(k=0) mod 4
                    self.assertAlmostEqual(
                        abs(cmath.exp(1j * (math.pi / 2.0) * ((p_out - k) % 4)) - phase),
                        0.0,
                        delta=TOL,
                    )


if __name__ == "__main__":
    unittest.main(verbosity=2)
