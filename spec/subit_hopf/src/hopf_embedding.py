"""Hopf embedding E: D -> S^3 and projection H: S^3 -> S^2, plus alternatives (HF-014)."""

from __future__ import annotations

import cmath
import math
from typing import Callable, Dict, List, Tuple

from subit_domain import SubitState, all_subit_states, subit_lee_distance

S3Point = Tuple[complex, complex]
S2Point = Tuple[float, float, float]


def s3_norm_sq(pt: S3Point) -> float:
    """Return |z1|^2 + |z2|^2."""
    z1, z2 = pt
    return (z1.real ** 2 + z1.imag ** 2) + (z2.real ** 2 + z2.imag ** 2)


def s2_norm_sq(pt: S2Point) -> float:
    """Return X^2 + Y^2 + Z^2."""
    x, y, z = pt
    return x ** 2 + y ** 2 + z ** 2


def s3_chordal_distance(a: S3Point, b: S3Point) -> float:
    """Euclidean (chordal) distance in C^2 = R^4 between two points on S^3."""
    dz1 = a[0] - b[0]
    dz2 = a[1] - b[1]
    return math.sqrt((dz1.real ** 2 + dz1.imag ** 2) + (dz2.real ** 2 + dz2.imag ** 2))


def s2_chordal_distance(a: S2Point, b: S2Point) -> float:
    """Euclidean distance in R^3 between two points on S^2."""
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def embed_v02(s: SubitState) -> S3Point:
    """Initial embedding E(w, p, t) from SUBIT-HOPF v0.2 Section 3.3.

    eta = (2w + 1) * pi / 16
    xi1 = p * pi / 2
    xi2 = t * pi / 2
    z1 = cos(eta) * exp(i * xi1)
    z2 = sin(eta) * exp(i * xi2)
    """
    eta = (2 * s.w + 1) * math.pi / 16.0
    xi1 = s.p * math.pi / 2.0
    xi2 = s.t * math.pi / 2.0
    z1 = math.cos(eta) * cmath.exp(1j * xi1)
    z2 = math.sin(eta) * cmath.exp(1j * xi2)
    return (z1, z2)


def embed_phase_twisted(s: SubitState) -> S3Point:
    """Alternative embedding preserving Delta Z_4 invariance with w-dependent azimuth twist."""
    eta = (2 * s.w + 1) * math.pi / 16.0
    xi1 = s.p * math.pi / 2.0 + s.w * math.pi / 8.0
    xi2 = s.t * math.pi / 2.0 - s.w * math.pi / 8.0
    z1 = math.cos(eta) * cmath.exp(1j * xi1)
    z2 = math.sin(eta) * cmath.exp(1j * xi2)
    return (z1, z2)


def embed_cyclic_w_torus(s: SubitState) -> S3Point:
    """Alternative embedding attempting cyclic w symmetry via 2-latitude + pi-shift.

    Maps w in {0,1,2,3} to two latitudes eta in {pi/6, pi/3} and a pi/4 azimuth shift
    so that w=0 and w=3 stay closer than opposite poles, while remaining injective
    and Delta Z_4 invariant.
    """
    # w=0 -> (pi/6, 0), w=1 -> (pi/3, 0), w=2 -> (pi/3, pi/4), w=3 -> (pi/6, pi/4)
    # Note: Hamming/Lee neighbors in Z_4 are adjacent in (lat, shift).
    eta = math.pi / 6.0 if s.w in (0, 3) else math.pi / 3.0
    shift = 0.0 if s.w in (0, 1) else math.pi / 4.0
    xi1 = s.p * math.pi / 2.0
    xi2 = s.t * math.pi / 2.0 + shift
    z1 = math.cos(eta) * cmath.exp(1j * xi1)
    z2 = math.sin(eta) * cmath.exp(1j * xi2)
    return (z1, z2)


def hopf_project(pt: S3Point) -> S2Point:
    """Classical Hopf projection H: S^3 -> S^2 (Section 3.1).

    X = 2 Re(conj(z1) * z2)
    Y = 2 Im(conj(z1) * z2)
    Z = |z1|^2 - |z2|^2
    """
    z1, z2 = pt
    prod = z1.conjugate() * z2
    x = 2.0 * prod.real
    y = 2.0 * prod.imag
    z = (z1.real ** 2 + z1.imag ** 2) - (z2.real ** 2 + z2.imag ** 2)
    return (x, y, z)


def hopf_project_analytic_v02(s: SubitState) -> S2Point:
    """Closed-form Hopf projection for E_v02 (Section 4) for symbolic/numerical cross-check."""
    eta = (2 * s.w + 1) * math.pi / 16.0
    diff_angle = math.pi * (s.t - s.p) / 2.0
    x = math.sin(2.0 * eta) * math.cos(diff_angle)
    y = math.sin(2.0 * eta) * math.sin(diff_angle)
    z = math.cos(2.0 * eta)
    return (x, y, z)


def evaluate_embedding(
    name: str,
    embed_fn: Callable[[SubitState], S3Point],
    tol: float = 1e-9,
) -> Dict[str, float | int | bool | str]:
    """Evaluate injectivity, S^3/S^2 norms, quotient size, and Lee-vs-S^3 metric correlation."""
    states = all_subit_states()
    embedded = [embed_fn(s) for s in states]
    projected = [hopf_project(pt) for pt in embedded]

    # Check uniqueness in S^3
    unique_s3 = 0
    for i in range(len(embedded)):
        is_new = True
        for j in range(i):
            if s3_chordal_distance(embedded[i], embedded[j]) <= tol:
                is_new = False
                break
        if is_new:
            unique_s3 += 1

    # Cluster projected points
    clusters: List[S2Point] = []
    for p in projected:
        if not any(s2_chordal_distance(p, c) <= tol for c in clusters):
            clusters.append(p)

    # Pearson correlation between Lee distance on Z_4^3 and chordal distance on S^3
    lee_dists: List[float] = []
    s3_dists: List[float] = []
    # Also check nearest-neighbor (Lee == 1) S^3 distance spread
    nn_s3_dists: List[float] = []
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            ld = subit_lee_distance(states[i], states[j])
            sd = s3_chordal_distance(embedded[i], embedded[j])
            lee_dists.append(float(ld))
            s3_dists.append(sd)
            if ld == 1:
                nn_s3_dists.append(sd)

    mean_l = sum(lee_dists) / len(lee_dists)
    mean_s = sum(s3_dists) / len(s3_dists)
    cov = sum((l - mean_l) * (s - mean_s) for l, s in zip(lee_dists, s3_dists))
    var_l = sum((l - mean_l) ** 2 for l in lee_dists)
    var_s = sum((s - mean_s) ** 2 for s in s3_dists)
    corr = cov / math.sqrt(var_l * var_s)

    return {
        "name": name,
        "unique_s3": unique_s3,
        "quotient_classes": len(clusters),
        "max_s3_norm_err": max(abs(s3_norm_sq(pt) - 1.0) for pt in embedded),
        "max_s2_norm_err": max(abs(s2_norm_sq(pt) - 1.0) for pt in projected),
        "lee_s3_pearson": corr,
        "nn_s3_min": min(nn_s3_dists),
        "nn_s3_max": max(nn_s3_dists),
        "nn_s3_ratio": max(nn_s3_dists) / min(nn_s3_dists),
    }
