"""Canonical U(1) connection derived from S^3 inner products & SUBIT-ALT equivariant maps (HF-Q04)."""

from __future__ import annotations

import cmath
import math
from typing import Dict, List, Sequence, Tuple

from discrete_connection import DiscreteGaugeConnection, QuotientNode
from fiber_equivalence import gauge_transform, quotient_coords
from hopf_embedding import S3Point, embed_v02
from subit_domain import SubitState


def s3_inner_product(a: S3Point, b: S3Point) -> complex:
    """Hermitian inner product <a, b> = conj(a1)*b1 + conj(a2)*b2 in C^2."""
    return a[0].conjugate() * b[0] + a[1].conjugate() * b[1]


def pancharatnam_link(s1: SubitState, s2: SubitState, tol: float = 1e-12) -> complex:
    """Canonical U(1) link variable U(s1 -> s2) = <E(s1), E(s2)> / |<E(s1), E(s2)>|."""
    ip = s3_inner_product(embed_v02(s1), embed_v02(s2))
    mag = abs(ip)
    if mag <= tol:
        raise ValueError(f"States {s1} and {s2} are orthogonal in S^3; link is undefined")
    return ip / mag


def canonical_section(node: QuotientNode) -> SubitState:
    """Canonical section sigma(w, d) = (w, 0, d) in Z_4^3."""
    w, d = node
    return SubitState(w=w, p=0, t=d)


def build_pancharatnam_connection(tol: float = 1e-9) -> DiscreteGaugeConnection:
    """Construct the canonical U(1) connection on G_B over nearest-neighbor (w, d) transitions.

    Uses the section sigma(w, d) = (w, 0, d) and Pancharatnam links U(sigma(a) -> sigma(b)).
    Any closed-loop holonomy is strictly invariant under arbitrary Delta Z_4 gauge choices
    T_{k_i}(sigma(a_i)) at every vertex.
    """
    conn = DiscreteGaugeConnection(tol=tol)
    for w in range(4):
        for d in range(4):
            a = (w, d)
            b_d = (w, (d + 1) % 4)
            b_w = ((w + 1) % 4, d)
            conn.set_edge(a, b_d, pancharatnam_link(canonical_section(a), canonical_section(b_d)))
            conn.set_edge(a, b_w, pancharatnam_link(canonical_section(a), canonical_section(b_w)))
    return conn


def lift_and_holonomy(
    closed_nodes: Sequence[QuotientNode],
    gauge_shifts: Sequence[int],
) -> complex:
    """Compute closed-loop Pancharatnam holonomy using arbitrary Delta Z_4 vertex lifts."""
    if len(closed_nodes) != len(gauge_shifts):
        raise ValueError("closed_nodes and gauge_shifts must have the same length")
    if closed_nodes[0] != closed_nodes[-1]:
        raise ValueError("Path must be closed")
    # Ensure start and end lift to the same total-space point
    shifts = list(gauge_shifts)
    shifts[-1] = shifts[0]
    lifted = [gauge_transform(canonical_section(n), k) for n, k in zip(closed_nodes, shifts)]
    hol = 1.0 + 0.0j
    for u, v in zip(lifted[:-1], lifted[1:]):
        hol *= pancharatnam_link(u, v)
    return hol


def count_delta_z4_equivariant_linear_maps() -> Dict[str, int]:
    """Count 3x3 matrices over Z_4 that commute with Delta Z_4 shift (0, 1, 1)^T.

    A linear map M over Z_4 commutes with T_1 iff M * (0, 1, 1)^T == (0, 1, 1)^T (mod 4),
    i.e.:
      M[0,1] + M[0,2] == 0 (mod 4)
      M[1,1] + M[1,2] == 1 (mod 4)
      M[2,1] + M[2,2] == 1 (mod 4)
    """
    total_equivariant = 0
    invertible_equivariant = 0

    for a00 in range(4):
        for a10 in range(4):
            for a20 in range(4):
                for a01 in range(4):
                    a02 = (-a01) % 4
                    for a11 in range(4):
                        a12 = (1 - a11) % 4
                        for a21 in range(4):
                            a22 = (1 - a21) % 4
                            total_equivariant += 1
                            # Determinant mod 4 (invertible in Z_4 iff det is odd: 1 or 3)
                            det = (
                                a00 * (a11 * a22 - a12 * a21)
                                - a01 * (a10 * a22 - a12 * a20)
                                + a02 * (a10 * a21 - a11 * a20)
                            ) % 4
                            if det in (1, 3):
                                invertible_equivariant += 1

    return {
        "total_equivariant": total_equivariant,
        "invertible_equivariant": invertible_equivariant,
    }


def induced_z4_fiber_shift(
    matrix: Tuple[Tuple[int, int, int], Tuple[int, int, int], Tuple[int, int, int]],
    node: QuotientNode,
) -> Tuple[QuotientNode, complex]:
    """Apply a Delta Z_4-equivariant 3x3 matrix M to sigma(node) and return (target_node, U(1)_phase)."""
    s = canonical_section(node)
    vec = (s.w, s.p, s.t)
    w_out = sum(matrix[0][j] * vec[j] for j in range(3)) % 4
    p_out = sum(matrix[1][j] * vec[j] for j in range(3)) % 4
    t_out = sum(matrix[2][j] * vec[j] for j in range(3)) % 4
    out_state = SubitState(w=w_out, p=p_out, t=t_out)
    return quotient_coords(out_state), cmath.exp(1j * (math.pi / 2.0) * p_out)
