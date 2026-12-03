## SUBIT-HOPF v0.2

## Canonical Embedding, Discrete Gauge Connection and Holonomy

**Specification Status:** RESEARCH DRAFT
**Version:** 0.2
**Module:** SUBIT-FIBER GEOMETRY
**Parent Architecture:** SUBIT
**Mathematical Foundation:** Hopf Fibration, U(1) Gauge Theory, Differential Geometry, Algebraic Topology
**Verification Target:** Python Reference Implementation + Lean Formalization

---

# 1. PURPOSE AND SCOPE

SUBIT-HOPF is an independent mathematical research module designed to investigate the relationship between discrete SUBIT states, continuous geometric spaces, fiber structures, phase transformations, topological invariants and path-dependent dynamics.

Its primary objective is to extend the mathematical representation of SUBIT beyond discrete state classification by introducing a geometric framework for studying multiple internal representations of the same observable configuration.

The module investigates five principal questions:

1. How can discrete SUBIT states be embedded into continuous geometric spaces?
2. How can different internal configurations produce the same observable projection?
3. How can transformations between configurations be represented through geometric connections?
4. How can path-dependent transformations generate nontrivial phase changes?
5. Under what conditions can a complete internal configuration be reconstructed from its observable projection and additional information?

The classical Hopf fibration serves as the initial reference construction.

The specification does not assume that SUBIT-64 is intrinsically equivalent to the Hopf fibration. Such a relationship must be established through explicit mathematical constructions and verification.

# 2. ARCHITECTURAL POSITION

SUBIT-HOPF is an independent geometric module.

It does not modify the foundational definitions of SUBIT-64 or replace the existing SUBIT hierarchy.

The canonical hierarchy remains:

SUBIT-64 ≼ₐ SUBIT⁺ ≼ₐ SUBIT-CAT ≼ₐ SUBIT-∞

SUBIT-HOPF provides additional geometric functionality that may interact with:

- SUBIT-64: discrete state representation.
- SUBIT-ALT: algebraic and cyclic structures.
- SUBIT-CAT: structural relationships and transformations.
- SUBIT-WARP: boundary geometry and spectral operators.
- SUBIT-∞: infinite structures and dynamics.

No integration is considered canonical until compatibility has been demonstrated.

# 3. MATHEMATICAL FOUNDATIONS

## 3.1. Classical Hopf Fibration

The classical Hopf fibration is:

S¹ → S³ → S²

Its components are:

- Total space: S³.
- Base space: S².
- Fiber: S¹.
- Structure group: U(1).
- Projection: Hopf map.

The total space is the unit sphere in the complex two-dimensional space.

Its points are pairs of complex coordinates z1 and z2 satisfying:

|z1|² + |z2|² = 1

The Hopf projection maps each point of S³ to a point on S².

In Cartesian coordinates:

X = 2 Re(conjugate(z1) × z2)

Y = 2 Im(conjugate(z1) × z2)

Z = |z1|² − |z2|²

Every point of S² has a complete fiber homeomorphic to S¹.

Different fibers of the standard Hopf fibration are linked circles in S³.

The standard Hopf fibration is nontrivial and has a first Chern number of absolute value 1, with sign depending on orientation conventions.

## 3.2. SUBIT Discrete Domain

The initial discrete domain is:

D = Z₄ × Z₄ × Z₄

D contains 64 configurations.

Each configuration is represented by:

s = (w, p, t)

Where:

- w represents WHO.
- p represents WHERE.
- t represents WHEN.

Each coordinate belongs to Z₄.

The Gray ordering is:

00 → 0
10 → 1
11 → 2
01 → 3

The ordering must be preserved in every implementation.

The original SUBIT binary encoding remains unchanged.

## 3.3. Geometric Embedding

The initial embedding E maps each discrete configuration into S³.

Define:

η = (2w + 1)π / 16

ξ1 = pπ / 2

ξ2 = tπ / 2

Then:

z1 = cos(η) × exp(iξ1)

z2 = sin(η) × exp(iξ2)

The resulting point is:

E(w,p,t) = (z1,z2)

This construction satisfies:

|z1|² + |z2|² = 1

The proposed embedding is injective over the 64 discrete configurations.

It is an initial research construction, not a proven canonical embedding.

# 4. DISCRETE HOPF PROJECTION

Applying the Hopf map produces:

X = sin(2η) × cos(π(t − p)/2)

Y = sin(2η) × sin(π(t − p)/2)

Z = cos(2η)

The projection depends on:

- WHO coordinate w.
- The cyclic difference between WHEN and WHERE.

It does not depend on the common cyclic shift of WHERE and WHEN.

This creates a discrete equivalence relation.

## 4.1. Gauge Transformation

Define:

Tₖ(w,p,t) = (w, p+k mod 4, t+k mod 4)

Where k belongs to Z₄.

The transformations satisfy:

Tₖ(Tⱼ(s)) = T₍ₖ₊ⱼ₎(s)

The projection is invariant:

H(E(Tₖ(s))) = H(E(s))

The transformation group is:

ΔZ₄ = {(0,k,k) : k belongs to Z₄}

## 4.2. Discrete Equivalence

Define:

s₁ \~H s₂

if and only if:

H(E(s₁)) = H(E(s₂))

The resulting quotient space contains 16 equivalence classes.

Each equivalence class contains exactly four discrete states.

Therefore:

64 = 16 × 4

The quotient is isomorphic to:

Z₄ × Z₄

Its coordinates may be represented as:

(w, d)

where:

d = t − p mod 4

This is a discrete quotient construction associated with the Hopf projection.

It must not be confused with the complete continuous Hopf fibration.

# 5. SUBIT-FIBER MODEL

The general fiber model is defined as:

SUBIT-FIBER = (B, E, F, π, G, A)

Where:

- B: base space.
- E: total space.
- F: fiber.
- π: projection.
- G: structure group.
- A: connection, when defined.

The model distinguishes four levels:

1. Full state.
2. Observable projection.
3. Internal fiber representation.
4. Transformation history.

The principal conceptual rule is:

Observable equivalence does not imply structural identity.

A complete representation may contain information not available through its projection.

# 6. CONTINUOUS FIBER COMPLETION

For the classical Hopf construction:

- Base space is S².
- Total space is S³.
- Every complete fiber is S¹.

The discrete SUBIT construction provides four selected representatives on each of 16 fibers.

These four representatives are samples of the continuous circle.

They are not the complete fiber.

The distinction between discrete representatives and continuous completion must be preserved in every implementation and mathematical proof.

# 7. DISCRETE GAUGE CONNECTION

SUBIT-HOPF introduces a graph-based model of phase transport.

Define:

G_B = (V_B, E_B)

Where:

- V_B contains the 16 projected configurations.
- E_B contains permitted directed transitions.

Each directed edge (a,b) receives a phase transport coefficient:

U_ab belonging to U(1).

The reverse edge must satisfy:

U_ba = inverse(U_ab)

For a path:

γ = (a0, a1, ..., an)

the transported phase is determined by the ordered product of edge coefficients.

For a closed path:

a0 = an

the discrete holonomy is:

Hol(γ) = U_a0a1 × U_a1a2 × ... × U_an-1an

The result belongs to U(1).

## 7.1. Discrete Curvature

For an oriented elementary cycle c:

F(c) = product of U_ab over all directed edges in c.

This defines the cycle holonomy.

The discrete curvature must be distinguished from the differential-geometric curvature of the continuous Hopf connection.

A correspondence between these two structures requires a specified discretization scheme.

# 8. CONTINUOUS CONNECTION AND CURVATURE

Using Hopf coordinates:

z1 = cos(η) × exp(iξ1)

z2 = sin(η) × exp(iξ2)

Define the standard real connection:

A = cos²(η) dξ1 + sin²(η) dξ2

Its curvature is:

F = dA

F = sin(2η) dη ∧ (dξ2 − dξ1)

The first Chern number is obtained by integrating the curvature over the oriented base sphere and normalizing by 2π.

Its absolute value is 1.

The following distinctions are mandatory:

- Connection: local rule for phase transport.
- Curvature: local geometric measure of nontriviality.
- Chern class: global topological invariant.

These objects are related but not interchangeable.

# 9. HOLONOMY AND PHASE HISTORY

SUBIT-HOPF introduces the concept of PHASE HISTORY.

A trajectory in the base space may be closed while its transported phase changes.

Therefore:

Returning to the same observable configuration does not necessarily imply returning to the same complete geometric configuration.

Define:

HOPF_HOLONOMY(γ)

as the phase transformation accumulated along a closed trajectory.

Define:

HOPF_TRANSPORT(γ, θ₀)

as the phase obtained by transporting the initial phase θ₀ along a specified path.

The implementation must distinguish:

- Discrete transition history.
- Continuous geometric phase.
- Observable state.
- Full internal representation.

Phase history is not automatically equivalent to memory or semantic context.

A formal relationship must be established separately.

# 10. CONTEXTUAL GEOMETRY

Introduce a context space C.

A context-dependent connection may be represented as:

A = A(C)

The corresponding curvature becomes:

F(C) = dA(C)

The holonomy becomes:

Hol(γ,C)

This provides a mathematical framework for investigating whether context changes the geometry of permissible transformations.

Potential applications include:

- Context-dependent information representation.
- Cognitive models.
- Adaptive AI architectures.
- State-history reconstruction.
- SUBIT-CHESS position-history analysis.

The contextual connection is a research proposal, not an established property of the SUBIT architecture.

# 11. SUBIT-WARP INTEGRATION

SUBIT-HOPF may interact with SUBIT-WARP through geometric and spectral constructions.

The proposed interface includes:

- Base-space projection.
- Fiber representation.
- Fiber-dependent operators.
- Total-space differential operators.
- Spectral reconstruction.

The primary operator is the Laplace-Beltrami operator on the total space.

The spectral relationship between the total space, base and fiber must account for the connection and the nontrivial geometry of the fibration.

A simple addition of independent base and fiber spectra is not assumed.

Integration with Tree∞ requires a separate construction.

# 12. SUBIT-HOPF-TREE

The proposed extension investigates the relationship between infinite tree structures and geometric fibers.

Define:

T∞ = {1,2,3}^N

Let ∂T∞ denote the boundary space.

Investigate mappings:

Φ: ∂T∞ → B

and possible lifts:

Φ̃: ∂T∞ → E

subject to:

π ∘ Φ̃ = Φ

Three research models are proposed:

A. Fixed Fiber Model

Every admissible boundary configuration receives a fiber representation.

B. Variable Fiber Model

Fiber structure depends on the boundary configuration.

C. Hierarchical Fiber Model

Each level of the tree contains a compatible fiber structure.

Model C is the preferred initial research direction.

No claim is made that Tree∞ naturally generates S³ or the Hopf fibration.

# 13. CANONICAL EMBEDDING CRITERIA

The initial embedding must be evaluated against five criteria.

C1. Injectivity

Different discrete states must have different total-space representations.

C2. Structural Compatibility

The embedding should preserve selected relationships between discrete states.

C3. Group Compatibility

Relevant discrete transformations should have consistent geometric representations.

C4. Symmetry Compatibility

The embedding must identify which SUBIT symmetries are preserved or broken.

C5. Minimality

The construction should avoid unnecessary parameters and arbitrary assumptions.

The evaluation must consider the semantic asymmetry of WHO, WHERE and WHEN.

An embedding that treats all three coordinates identically is not automatically preferable.

# 14. EXPERIMENTAL REQUIREMENTS

The independent Python reference implementation must verify:

HF-001: Generation of all 64 SUBIT states.

HF-002: Uniqueness of all 64 embedded points.

HF-003: Unit norm of every S³ point.

HF-004: Correct Hopf projection.

HF-005: Unit norm of every projected S² point.

HF-006: Exactly 16 distinct projected configurations.

HF-007: Exactly four representatives per equivalence class.

HF-008: Invariance under all four ΔZ₄ transformations.

HF-009: Correct Gray coordinate mapping.

HF-010: Correct cyclic transformation composition.

HF-011: Correct orientation of discrete paths.

HF-012: Correct inverse transport on reversed edges.

HF-013: Consistent discrete holonomy calculations.

HF-014: Numerical comparison of alternative embeddings.

HF-015: Numerical investigation of continuous fiber reconstruction.

Numerical tests must use appropriate floating-point tolerances.

Exact symbolic identities should be tested independently whenever possible.

# 15. FORMAL VERIFICATION: LEAN TARGETS

The following formalization targets are proposed.

## Foundational Targets

HF-LEAN-001: Definition of SUBIT-64 as Z₄³.

HF-LEAN-002: Correct Gray coordinate mapping.

HF-LEAN-003: Definition of HopfPoint.

HF-LEAN-004: Unit norm of the embedding.

HF-LEAN-005: Injectivity of the proposed embedding.

HF-LEAN-006: Definition of the Hopf projection.

HF-LEAN-007: Unit norm of the projected point.

HF-LEAN-008: Projection invariance under ΔZ₄.

HF-LEAN-009: Definition of the discrete equivalence relation.

HF-LEAN-010: Proof of 16 equivalence classes.

HF-LEAN-011: Proof of four representatives per class.

## Geometric Targets

HF-LEAN-020: Definition of the U(1) action.

HF-LEAN-021: Definition of the continuous fiber.

HF-LEAN-022: Local trivialization.

HF-LEAN-023: Transition functions.

HF-LEAN-024: Connection properties.

HF-LEAN-025: Curvature definition.

HF-LEAN-026: First Chern number.

HF-LEAN-027: Nontriviality of the Hopf fibration.

HF-LEAN-028: Linking properties of distinct fibers.

## Dynamic Targets

HF-LEAN-040: Definition of discrete transport.

HF-LEAN-041: Reverse-edge transport law.

HF-LEAN-042: Path composition.

HF-LEAN-043: Closed-path holonomy.

HF-LEAN-044: Gauge transformation behavior.

HF-LEAN-045: Context-dependent connection.

HF-LEAN-046: Tree∞ compatibility conditions.

Lean formalization must distinguish proven results from definitions and assumptions.

A computational test is not a substitute for a mathematical proof.

# 16. OPEN RESEARCH QUESTIONS

HF-Q01: Does a canonical SUBIT embedding into S³ exist?

HF-Q02: Can the embedding preserve the natural cyclic metric of SUBIT-64?

HF-Q03: Which permutations of WHO, WHERE and WHEN are compatible with the construction?

HF-Q04: Can a natural discrete U(1) connection be derived from SUBIT transitions?

HF-Q05: Under what conditions does discrete holonomy converge to continuous Hopf holonomy?

HF-Q06: Can context be represented through a variable geometric connection?

HF-Q07: Can the construction be extended to Tree∞?

HF-Q08: Can the complete geometry be reconstructed from projections and phase history?

HF-Q09: What spectral information is lost under projection?

HF-Q10: Can fiber geometry provide a useful formal mechanism for representing information that is unavailable in the observable state?

# 17. IMPLEMENTATION ARCHITECTURE

The proposed project structure:

SUBIT-HOPF/

```
README.md

SPEC/
    SUBIT_HOPF_v0.2.md
    MATHEMATICAL_FOUNDATIONS.md
    OPEN_QUESTIONS.md
    CLAIMS_REGISTRY.md

THEORY/
    HOPF_FIBRATION.md
    DISCRETE_EMBEDDING.md
    GAUGE_CONNECTION.md
    HOLONOMY.md
    CONTEXTUAL_GEOMETRY.md
    TREE_EXTENSION.md
    SPECTRAL_EXTENSION.md

SRC/
    subit_domain.py
    gray_mapping.py
    hopf_embedding.py
    hopf_projection.py
    fiber_equivalence.py
    discrete_connection.py
    holonomy.py
    reconstruction.py

TESTS/
    test_domain.py
    test_embedding.py
    test_projection.py
    test_equivalence.py
    test_connection.py
    test_holonomy.py
    test_reconstruction.py

LEAN/
    Main.lean
    Domain.lean
    Embedding.lean
    Projection.lean
    Equivalence.lean
    Connection.lean
    Holonomy.lean

RESULTS/
    EXPERIMENT_LOG.md
    VERIFICATION_STATUS.md
```

This is a proposed structure and does not imply that these files have already been created.

# 18. CLAIMS AND EVIDENCE POLICY

Every mathematical statement must have an explicit status.

PROVEN:

Established mathematical results with complete derivations or formal proofs.

CONSTRUCTED:

Explicit mathematical objects with verified definitions and properties.

NUMERICALLY VERIFIED:

Properties supported by reproducible computational experiments within stated tolerances.

CONJECTURED:

Mathematically plausible statements that remain unproven.

OPEN:

Questions without established answers.

UNVERIFIED:

Statements requiring independent checking.

The classical Hopf fibration is established mathematics.

The proposed embedding of SUBIT-64 is a constructed mathematical object.

Its injectivity, projection properties and discrete quotient structure are mathematically derivable.

Its canonical status remains open.

Its semantic interpretation remains a research hypothesis.

# 19. DEVELOPMENT PRINCIPLES

The following principles are mandatory:

1. DO NOT COLLAPSE — CONTEXTUALIZE.
2. Preserve the original SUBIT-64 encoding.
3. Do not confuse discrete fibers with continuous fibers.
4. Do not confuse geometric phase with semantic memory.
5. Do not assume all projections preserve information.
6. Do not claim canonicality without proof.
7. Separate mathematical theorems from physical interpretations.
8. Preserve the independence of SUBIT-HOPF.
9. Require reproducible computational tests.
10. Require formal verification for designated theorem targets.
11. Do not modify the stable SUBIT-∞ core without explicit authorization.
12. Do not publish repository changes without explicit authorization.

# 20. DEVELOPMENT ROADMAP

PHASE 1 — DISCRETE GEOMETRIC FOUNDATION

Implement the 64-state domain, embedding and Hopf projection.

PHASE 2 — EQUIVALENCE AND SYMMETRY

Prove the 16-class quotient structure and group invariance.

PHASE 3 — CONTINUOUS COMPLETION

Construct complete fibers and verify their relationship to the classical Hopf fibration.

PHASE 4 — DISCRETE GAUGE GEOMETRY

Implement U(1) edge transport, discrete curvature and holonomy.

PHASE 5 — CANONICALITY INVESTIGATION

Compare alternative embeddings and test structural compatibility.

PHASE 6 — FORMAL VERIFICATION

Formalize foundational mathematical properties in Lean.

PHASE 7 — SUBIT-WARP INTERFACE

Investigate spectral operators and geometric reconstruction.

PHASE 8 — TREE∞ EXTENSION

Investigate hierarchical fiber geometry.

PHASE 9 — GENERALIZATION

Determine whether SUBIT-FIBER can be generalized beyond the classical Hopf construction.

# 21. EXPECTED OUTCOME

SUBIT-HOPF aims to establish a mathematical framework in which a discrete state, its observable projection, its internal geometric representation and its transformation history are treated as distinct but related objects.

Its potential contribution is a formal bridge between:

- Discrete algebraic structures.
- Continuous geometry.
- Fiber bundles.
- Gauge connections.
- Topological invariants.
- Path-dependent dynamics.
- Spectral reconstruction.
- Infinite hierarchical structures.

The central research proposition is:

A complete description of a system may require not only its observable state, but also the geometry of its possible representations and the transformation structure connecting them.

SUBIT-HOPF is the first reference implementation of this proposition within SUBIT-FIBER GEOMETRY.

**END OF SPECIFICATION**

**SUBIT-HOPF v0.2 — RESEARCH DRAFT**
