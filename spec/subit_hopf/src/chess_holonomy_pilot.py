"""SUBIT-CHESS holonomy pilot (SUBIT-HOPF v0.2 Sections 9-10).

Demonstrates how closed trajectories in the 16-class observable quotient space V_B
can accumulate distinct U(1) geometric phase (PHASE HISTORY) despite returning to
the exact same observable quotient state (w, d).

Note (Principle 4): Geometric phase Hol(gamma) is a formal path invariant on G_B,
not a claim of semantic memory.
"""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass
from typing import Dict, List, Sequence

from canonical_connection import build_pancharatnam_connection, canonical_section, pancharatnam_link
from discrete_connection import DiscreteGaugeConnection, QuotientNode


@dataclass(frozen=True)
class ChessCycleResult:
    label: str
    path: List[QuotientNode]
    holonomy: complex
    phase_rad: float
    start_node: QuotientNode
    end_node: QuotientNode


def build_contextual_chess_connection(context_flux: float = 1.0, tol: float = 1e-9) -> DiscreteGaugeConnection:
    """Build a context-dependent U(1) connection A(C) on G_B.

    For context_flux == 1.0, this coincides with the canonical Pancharatnam connection.
    For other context values C (e.g., closed vs open pawn structure), w-transitions
    acquire a contextual phase modulation while preserving U_ba = conj(U_ab).
    """
    conn = DiscreteGaugeConnection(tol=tol)
    for w in range(4):
        for d in range(4):
            a = (w, d)
            b_d = (w, (d + 1) % 4)
            b_w = ((w + 1) % 4, d)
            u_d = pancharatnam_link(canonical_section(a), canonical_section(b_d))
            u_w_base = pancharatnam_link(canonical_section(a), canonical_section(b_w))
            u_w_ctx = u_w_base * cmath.exp(1j * (context_flux - 1.0) * (math.pi / 4.0) * d)
            conn.set_edge(a, b_d, u_d)
            conn.set_edge(a, b_w, u_w_ctx)
    return conn


def evaluate_chess_trajectory(
    label: str,
    closed_path: Sequence[QuotientNode],
    conn: DiscreteGaugeConnection,
) -> ChessCycleResult:
    """Evaluate closed-loop holonomy Hol(gamma) for a chess quotient trajectory."""
    hol = conn.holonomy(closed_path)
    return ChessCycleResult(
        label=label,
        path=list(closed_path),
        holonomy=hol,
        phase_rad=cmath.phase(hol),
        start_node=closed_path[0],
        end_node=closed_path[-1],
    )


def run_chess_holonomy_demo() -> Dict[str, ChessCycleResult]:
    """Compare null-homotopic repetition, triangulation cycle, reverse cycle, and context shift."""
    base_conn = build_pancharatnam_connection()
    locked_conn = build_contextual_chess_connection(context_flux=1.5)

    # 1. Trivial back-and-forth repetition: (0,0) -> (1,0) -> (0,0)
    trivial_loop = [(0, 0), (1, 0), (0, 0)]
    # 2. Triangulation loop returning to same observable (0,0) via tempo shift d=0->1
    triangulation_loop = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
    # 3. Reverse-oriented triangulation loop
    reverse_loop = list(reversed(triangulation_loop))

    return {
        "trivial_repetition": evaluate_chess_trajectory("Trivial Repetition", trivial_loop, base_conn),
        "triangulation_fwd": evaluate_chess_trajectory("Triangulation (Forward)", triangulation_loop, base_conn),
        "triangulation_rev": evaluate_chess_trajectory("Triangulation (Reverse)", reverse_loop, base_conn),
        "triangulation_ctx": evaluate_chess_trajectory("Triangulation (Context C=1.5)", triangulation_loop, locked_conn),
    }
