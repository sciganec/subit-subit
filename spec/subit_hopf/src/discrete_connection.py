"""Discrete U(1) gauge connection, holonomy, and discrete curvature (Section 7, HF-011..013)."""

from __future__ import annotations

import cmath
import math
from typing import Dict, List, Sequence, Tuple

QuotientNode = Tuple[int, int]  # (w, d) with w in Z_4, d in Z_4
Edge = Tuple[QuotientNode, QuotientNode]


class DiscreteGaugeConnection:
    """Graph-based U(1) gauge connection G_B = (V_B, E_B) over the 16 quotient classes."""

    def __init__(self, tol: float = 1e-9) -> None:
        self.tol = tol
        self.nodes: List[QuotientNode] = [(w, d) for w in range(4) for d in range(4)]
        self.edges: Dict[Edge, complex] = {}

    def set_edge(self, a: QuotientNode, b: QuotientNode, u_ab: complex) -> None:
        """Set directed edge transport U_ab in U(1) and enforce U_ba = inverse(U_ab)."""
        if a not in self.nodes or b not in self.nodes:
            raise ValueError(f"Unknown quotient node in edge {(a, b)}")
        if abs(abs(u_ab) - 1.0) > self.tol:
            raise ValueError(f"Transport coefficient must lie in U(1), got |u|={abs(u_ab)}")
        self.edges[(a, b)] = u_ab
        self.edges[(b, a)] = u_ab.conjugate()

    def get_edge(self, a: QuotientNode, b: QuotientNode) -> complex:
        if (a, b) not in self.edges:
            raise KeyError(f"Edge {(a, b)} is not defined in G_B")
        return self.edges[(a, b)]

    def transport(self, path: Sequence[QuotientNode], initial_phase: float = 0.0) -> complex:
        """Compute HOPF_TRANSPORT(gamma, theta_0) along an oriented path."""
        if len(path) < 2:
            raise ValueError("Path must contain at least 2 nodes")
        state = cmath.exp(1j * initial_phase)
        for u, v in zip(path[:-1], path[1:]):
            state *= self.get_edge(u, v)
        return state

    def holonomy(self, closed_path: Sequence[QuotientNode]) -> complex:
        """Compute HOPF_HOLONOMY(gamma) for a closed path (a0 == an)."""
        if len(closed_path) < 3 or closed_path[0] != closed_path[-1]:
            raise ValueError("Closed path must have length >= 3 and start == end")
        return self.transport(closed_path, initial_phase=0.0)

    def cycle_curvature_angle(self, closed_path: Sequence[QuotientNode]) -> float:
        """Return accumulated phase angle in (-pi, pi] for an elementary cycle."""
        return cmath.phase(self.holonomy(closed_path))


def build_hopf_plaquette_connection(flux_scale: float = 1.0) -> DiscreteGaugeConnection:
    """Build a canonical-candidate U(1) connection on the Z_4 x Z_4 quotient torus.

    Uses a Landau-like discrete gauge on (w, d):
    - Steps in d: (w, d) -> (w, (d + 1) mod 4) carry trivial phase 1
    - Steps in w: (w, d) -> ((w + 1) mod 4, d) carry phase exp(i * flux_scale * (pi/2) * d)
    Wait: for periodic w mod 4, elementary plaquettes (w,d)->(w+1,d)->(w+1,d+1)->(w,d+1)->(w,d)
    acquire uniform curvature exp(i * flux_scale * pi / 2) for d in {0,1,2}.
    """
    conn = DiscreteGaugeConnection()
    for w in range(4):
        for d in range(4):
            u = (w, d)
            v_d = (w, (d + 1) % 4)
            v_w = ((w + 1) % 4, d)
            conn.set_edge(u, v_d, 1.0 + 0.0j)
            conn.set_edge(u, v_w, cmath.exp(1j * flux_scale * (math.pi / 2.0) * d))
    return conn
