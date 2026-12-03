"""Tests for the SUBIT-CHESS holonomy pilot (Sections 9-10)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from chess_holonomy_pilot import run_chess_holonomy_demo

TOL = 1e-9


class TestChessHolonomyPilot(unittest.TestCase):
    def test_chess_holonomy_distinguishes_trajectories(self) -> None:
        results = run_chess_holonomy_demo()

        triv = results["trivial_repetition"]
        fwd = results["triangulation_fwd"]
        rev = results["triangulation_rev"]
        ctx = results["triangulation_ctx"]

        # All loops start and end at the exact same observable quotient node (0, 0)
        for res in (triv, fwd, rev, ctx):
            self.assertEqual(res.start_node, (0, 0))
            self.assertEqual(res.end_node, (0, 0))
            self.assertAlmostEqual(abs(res.holonomy), 1.0, delta=TOL)

        # Trivial back-and-forth has zero phase
        self.assertAlmostEqual(triv.phase_rad, 0.0, delta=TOL)

        # Triangulation accumulates nonzero phase and flips sign under reversal
        self.assertGreater(abs(fwd.phase_rad), 0.1)
        self.assertAlmostEqual(fwd.phase_rad + rev.phase_rad, 0.0, delta=TOL)

        # Contextual connection A(C) alters holonomy on the same observable loop
        self.assertGreater(abs(ctx.phase_rad - fwd.phase_rad), 0.1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
