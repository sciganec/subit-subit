"""Verification suite for SUBIT-HOPF v0.2 experimental requirements HF-001 .. HF-015."""

from __future__ import annotations

import cmath
import math
import sys
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from discrete_connection import build_hopf_plaquette_connection
from fiber_equivalence import build_quotient_classes, gauge_transform, reconstruct_fiber_circle
from hopf_embedding import (
    embed_cyclic_w_torus,
    embed_phase_twisted,
    embed_v02,
    evaluate_embedding,
    hopf_project,
    hopf_project_analytic_v02,
    s2_chordal_distance,
    s2_norm_sq,
    s3_chordal_distance,
    s3_norm_sq,
)
from subit_domain import (
    GRAY_BITS_TO_Z4,
    SubitState,
    all_subit_states,
    verify_gray_isometry,
)

TOL = 1e-9


class TestSubitHopfV02(unittest.TestCase):
    def test_hf001_64_states(self) -> None:
        """HF-001: Generation of all 64 SUBIT states."""
        states = all_subit_states()
        self.assertEqual(len(states), 64)
        self.assertEqual(len(set(states)), 64)

    def test_hf002_unique_embedded_points(self) -> None:
        """HF-002: Uniqueness of all 64 embedded points in S^3."""
        pts = [embed_v02(s) for s in all_subit_states()]
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                self.assertGreater(s3_chordal_distance(pts[i], pts[j]), 1e-6)

    def test_hf003_unit_norm_s3(self) -> None:
        """HF-003: Unit norm of every S^3 point."""
        for s in all_subit_states():
            self.assertAlmostEqual(s3_norm_sq(embed_v02(s)), 1.0, delta=TOL)

    def test_hf004_correct_hopf_projection(self) -> None:
        """HF-004: Correct Hopf projection (numerical vs closed-form analytic)."""
        for s in all_subit_states():
            num = hopf_project(embed_v02(s))
            ana = hopf_project_analytic_v02(s)
            self.assertLessEqual(s2_chordal_distance(num, ana), TOL)

    def test_hf005_unit_norm_s2(self) -> None:
        """HF-005: Unit norm of every projected S^2 point."""
        for s in all_subit_states():
            proj = hopf_project(embed_v02(s))
            self.assertAlmostEqual(s2_norm_sq(proj), 1.0, delta=TOL)

    def test_hf006_hf007_quotient_16_classes_of_4(self) -> None:
        """HF-006 & HF-007: Exactly 16 distinct projected configurations, 4 per class."""
        classes = build_quotient_classes(tol=TOL)
        self.assertEqual(len(classes), 16)
        for key, members in classes.items():
            self.assertEqual(len(members), 4, msg=f"Class {key} size != 4")
        # Distinct classes must have distinct S^2 projections
        reps = [hopf_project(embed_v02(members[0])) for members in classes.values()]
        for i in range(len(reps)):
            for j in range(i + 1, len(reps)):
                self.assertGreater(s2_chordal_distance(reps[i], reps[j]), 1e-6)

    def test_hf008_delta_z4_invariance(self) -> None:
        """HF-008: Invariance under all four Delta Z_4 transformations."""
        for s in all_subit_states():
            p0 = hopf_project(embed_v02(s))
            for k in range(4):
                sk = gauge_transform(s, k)
                pk = hopf_project(embed_v02(sk))
                self.assertLessEqual(s2_chordal_distance(p0, pk), TOL)

    def test_hf009_gray_coordinate_mapping(self) -> None:
        """HF-009: Correct Gray coordinate mapping and Lee==Hamming isometry."""
        self.assertEqual(GRAY_BITS_TO_Z4, {"00": 0, "10": 1, "11": 2, "01": 3})
        for s in all_subit_states():
            self.assertEqual(SubitState.from_bits(s.bits), s)
        self.assertTrue(verify_gray_isometry())

    def test_hf010_cyclic_transformation_composition(self) -> None:
        """HF-010: Correct cyclic transformation composition T_k(T_j(s)) = T_{(k+j)%4}(s)."""
        for s in all_subit_states():
            for j in range(4):
                for k in range(4):
                    self.assertEqual(
                        gauge_transform(gauge_transform(s, j), k),
                        gauge_transform(s, (j + k) % 4),
                    )

    def test_hf011_hf012_hf013_discrete_connection_and_holonomy(self) -> None:
        """HF-011, HF-012, HF-013: Path orientation, inverse reverse edges, and holonomy."""
        conn = build_hopf_plaquette_connection(flux_scale=1.0)
        # HF-012: U_ba == inverse(U_ab)
        for (a, b), u_ab in conn.edges.items():
            u_ba = conn.get_edge(b, a)
            self.assertAlmostEqual(abs(u_ab * u_ba - 1.0), 0.0, delta=TOL)

        # HF-011 & HF-013: Elementary cycle curvature and orientation reversal
        plaquette = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
        hol_fwd = conn.holonomy(plaquette)
        hol_rev = conn.holonomy(list(reversed(plaquette)))
        # Forward plaquette accumulates exp(i * (-pi/2)) or exp(i * pi/2)
        self.assertAlmostEqual(abs(hol_fwd), 1.0, delta=TOL)
        self.assertAlmostEqual(abs(hol_fwd - cmath.exp(-1j * math.pi / 2.0)), 0.0, delta=TOL)
        self.assertAlmostEqual(abs(hol_fwd * hol_rev - 1.0), 0.0, delta=TOL)

    def test_hf014_alternative_embeddings_comparison(self) -> None:
        """HF-014: Numerical comparison of alternative embeddings."""
        res_v02 = evaluate_embedding("E_v02", embed_v02, tol=TOL)
        res_twist = evaluate_embedding("E_phase_twisted", embed_phase_twisted, tol=TOL)
        res_cyclic = evaluate_embedding("E_cyclic_w_torus", embed_cyclic_w_torus, tol=TOL)
        for res in (res_v02, res_twist, res_cyclic):
            self.assertEqual(res["unique_s3"], 64)
            self.assertEqual(res["quotient_classes"], 16)
            self.assertLessEqual(res["max_s3_norm_err"], TOL)
            self.assertLessEqual(res["max_s2_norm_err"], TOL)

    def test_hf015_continuous_fiber_reconstruction(self) -> None:
        """HF-015: Numerical investigation of continuous fiber reconstruction."""
        for w in range(4):
            for d in range(4):
                info = reconstruct_fiber_circle((w, d), n_samples=64, tol=TOL)
                self.assertTrue(info["valid"], msg=f"Fiber reconstruction failed for {(w, d)}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
