"""Delta Z_4 gauge transformations, 16-class quotient, and continuous fiber (HF-006..008, HF-015)."""

from __future__ import annotations

import cmath
import math
from collections import defaultdict
from typing import Dict, List, Tuple

from hopf_embedding import S2Point, S3Point, embed_v02, hopf_project, s2_chordal_distance, s3_chordal_distance
from subit_domain import SubitState, all_subit_states


def gauge_transform(s: SubitState, k: int) -> SubitState:
    """Apply T_k(w, p, t) = (w, (p + k) mod 4, (t + k) mod 4) (Section 4.1)."""
    k_mod = k % 4
    return SubitState(w=s.w, p=(s.p + k_mod) % 4, t=(s.t + k_mod) % 4)


def quotient_coords(s: SubitState) -> Tuple[int, int]:
    """Return canonical quotient coordinates (w, d) where d = (t - p) mod 4 (Section 4.2)."""
    return (s.w, (s.t - s.p) % 4)


def build_quotient_classes(tol: float = 1e-9) -> Dict[Tuple[int, int], List[SubitState]]:
    """Group all 64 states into the 16 equivalence classes (w, d) and verify H(E(s)) agreement."""
    classes: Dict[Tuple[int, int], List[SubitState]] = defaultdict(list)
    for s in all_subit_states():
        classes[quotient_coords(s)].append(s)

    # Verify each class has identical S^2 projection
    for key, members in classes.items():
        ref_proj = hopf_project(embed_v02(members[0]))
        for m in members[1:]:
            proj = hopf_project(embed_v02(m))
            if s2_chordal_distance(ref_proj, proj) > tol:
                raise AssertionError(f"Projection mismatch inside class {key}: {members[0]} vs {m}")

    return dict(classes)


def continuous_fiber_point(s: SubitState, theta: float) -> S3Point:
    """Apply U(1) fiber action exp(i * theta) * E_v02(s) (Section 6)."""
    z1, z2 = embed_v02(s)
    phase = cmath.exp(1j * theta)
    return (z1 * phase, z2 * phase)


def reconstruct_fiber_circle(
    base_class: Tuple[int, int],
    n_samples: int = 64,
    tol: float = 1e-9,
) -> Dict[str, object]:
    """Reconstruct the continuous S^1 fiber over (w, d) and verify discrete samples lie on it (HF-015)."""
    w, d = base_class
    rep = SubitState(w=w, p=0, t=d)
    target_s2: S2Point = hopf_project(embed_v02(rep))

    fiber_pts = [
        continuous_fiber_point(rep, 2.0 * math.pi * i / n_samples)
        for i in range(n_samples)
    ]
    max_proj_err = max(
        s2_chordal_distance(hopf_project(pt), target_s2) for pt in fiber_pts
    )

    # Verify all 4 discrete representatives T_k(rep) match theta = k * pi / 2
    discrete_errs: List[float] = []
    for k in range(4):
        tk_pt = embed_v02(gauge_transform(rep, k))
        cont_pt = continuous_fiber_point(rep, k * math.pi / 2.0)
        discrete_errs.append(s3_chordal_distance(tk_pt, cont_pt))

    return {
        "class": base_class,
        "n_samples": n_samples,
        "max_projection_err": max_proj_err,
        "max_discrete_match_err": max(discrete_errs),
        "valid": max_proj_err <= tol and max(discrete_errs) <= tol,
    }
