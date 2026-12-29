# SUBIT-TRIT v0.2.0
## Dynamic Pair of SUBIT-64 States — Specification

**Project:** SUBIT  
**Module:** `spec/subit_trit/`  
**Version:** 0.2.0  
**Status:** DRAFT · DYNAMIC PAIR MODEL  
**Date:** 29 December 2026  
**Base:** Canonical SUBIT-64; cyclic transition model from v0.1.1  
**Principle:** DO NOT COLLAPSE — CONTEXTUALIZE

---

## 0. Purpose and normative definition

SUBIT-TRIT is the dynamic pair of two SUBIT-64 states, including a particular two-round trajectory from the first state to the second.

A SUBIT-TRIT configuration consists of:

- six bits encoding the initial SUBIT-64 state;
- six trits encoding two successive global transition vectors;
- the final SUBIT-64 state, derived from the initial state and the two transition vectors.

The six trits are arranged as two triples. Each triple specifies one simultaneous transition round across WHO, WHERE, and WHEN.

**Normative definition:**

> SUBIT-TRIT is a dynamic ordered pair of SUBIT-64 states represented by the six-bit initial state and six trits specifying a particular two-round trajectory to the final state. Distinct two-round trajectories may connect the same ordered pair of endpoint states. The trajectory is part of the SUBIT-TRIT identity, not disposable metadata.

SUBIT-TRIT does not replace or modify canonical SUBIT-64.

## 1. Canonical SUBIT-64 compatibility

The canonical state remains:

```text
S = (WHO, WHERE, WHEN)
WHO   = (b1,b2)
WHERE = (b3,b4)
WHEN  = (b5,b6)
S ∈ {0,1}⁶
|S| = 64
```

Canonical pair encodings:

```text
WHO:   ME=10, WE=11, YOU=01, THEY=00
WHERE: EAST=10, SOUTH=11, WEST=01, NORTH=00
WHEN:  SPRING=10, SUMMER=11, AUTUMN=01, WINTER=00
```

For transition calculations, the four local bit-pairs use the selected cyclic coordinate:

```text
T = 10 = 0
B = 11 = 1
F = 01 = 2
N = 00 = 3
```

This index is an auxiliary coordinate for transition calculation. It does not replace the bit-pair representation or impose a truth/knowledge ordering on Belnap values.

## 2. Ternary alphabet and orientation

The local transition alphabet is:

```text
D = {−, 0, +}
```

Its operational meaning is:

- `+` — one forward step on the cycle;
- `0` — no movement (identity);
- `−` — one backward step on the cycle.

Chosen forward cycle:

```text
T → B → F → N → T
```

Chosen reverse cycle:

```text
T → N → F → B → T
```

The signs encode cycle orientation only. They do not mean logical affirmation/negation, improvement/deterioration, evidence addition/removal, or a truth-value ordering. The operator `0` is not the Belnap state `N`.

This cyclic orientation is a SUBIT-TRIT convention, not a consequence of Belnap-Dunn logic.

## 3. Local transition function

Let Q = {T,B,F,N} and define the cycle index ι:

```text
ι(T)=0, ι(B)=1, ι(F)=2, ι(N)=3

δ₂(q,+) = ι⁻¹((ι(q)+1) mod 4)
δ₂(q,0) = q
δ₂(q,−) = ι⁻¹((ι(q)−1) mod 4)
```

Complete local transition table:

| Source | − | 0 | + |
|---|---|---|---|
| T=10 | N=00 | T=10 | B=11 |
| B=11 | T=10 | B=11 | F=01 |
| F=01 | B=11 | F=01 | N=00 |
| N=00 | F=01 | N=00 | T=10 |

## 4. Local operator composition

Identify primitive operators with displacements in Z₄:

```text
− ↦ 3, 0 ↦ 0, + ↦ 1  (mod 4)
```

Sequential composition is addition modulo four. The derived half-turn h is:

```text
+ ∘ + = h
− ∘ − = h
+ ∘ − = 0
− ∘ + = 0

(+)³ = −
(−)³ = +
(+)⁴ = 0
(−)⁴ = 0
```

Here 0 on the right-hand side means the identity operator, not the Belnap state N. The complete local displacement group is Z₄. The primitive alphabet D contains three of its four displacements; the half-turn is composite.

## 5. SUBIT-TRIT data structure

A SUBIT-TRIT is:

```text
X = (A ; T₁ ; T₂)

A  ∈ SUBIT-64
T₁ ∈ D³
T₂ ∈ D³
```

Expanded:

```text
A = (WHO₀, WHERE₀, WHEN₀)
T₁ = (t₁WHO, t₁WHERE, t₁WHEN)
T₂ = (t₂WHO, t₂WHERE, t₂WHEN)
```

The six-bit component A is the initial state. T₁ and T₂ are ordered transition triples. The order is significant: T₁ is applied first, then T₂.

The intermediate state M and final state B are derived:

```text
M = Δ(A,T₁)
B = Δ(M,T₂)

A --T₁--> M --T₂--> B
```

Thus one SUBIT-TRIT contains 6 bits and 6 trits. The final six-bit state is derivable and is not an additional stored field in the minimal representation.

## 6. Global transition function

For a state S=(qWHO,qWHERE,qWHEN) and vector d=(dWHO,dWHERE,dWHEN):

```text
Δ(S,d) = (
  δ₂(qWHO,dWHO),
  δ₂(qWHERE,dWHERE),
  δ₂(qWHEN,dWHEN)
)
```

Each of the three coordinates acts independently in this version. A transition triple is applied synchronously: each coordinate selects one of −, 0, + during the same round.

The two transition triples are applied sequentially, not merged or reordered.

## 7. Dynamic-pair semantics

The endpoint pair associated with X is:

```text
Pair(X) = (A,B)
B = Δ(Δ(A,T₁),T₂)
```

The trajectory associated with X is:

```text
Path(X) = (A,M,B)
M = Δ(A,T₁)
```

Two SUBIT-TRIT configurations X and Y are distinct whenever their initial state or either ordered transition triple differs, even if they have the same final state and therefore the same endpoint pair.

Consequently, endpoint equality does not imply SUBIT-TRIT identity:

```text
Pair(X) = Pair(Y) does not imply X = Y
```

The model preserves the route, including intermediate state and direction choices, rather than retaining only the net displacement.

## 8. Cardinality and multiplicity

There are 64 choices for the initial state and 3³=27 choices for each transition triple:

```text
|SUBIT-TRIT| = 64 × 27 × 27
             = 64 × 3⁶
             = 46,656
```

There are 64²=4,096 ordered endpoint pairs of SUBIT-64 states. Therefore the number of SUBIT-TRIT configurations is greater than the number of ordered endpoint pairs.

For a fixed initial state A and final state B, let k be the number of the three coordinates whose final local state differs from the initial local state. In one coordinate, the number of ordered two-step sequences producing:
- zero net displacement is 3: (0,0), (+,−), (−,+);
- a +1 displacement is 2: (+,0), (0,+);
- a −1 displacement is 2: (−,0), (0,−);
- a half-turn (+2) is 2: (+,+), (−,−).

Therefore the number of two-round trajectories connecting a fixed ordered pair (A,B) is:

```text
N(A,B) = 3^(3−k) × 2^k
```

| Changed local coordinates k | Trajectories for each fixed ordered pair |
|---:|---:|
| 0 | 27 |
| 1 | 18 |
| 2 | 12 |
| 3 | 8 |

The multiplicities sum consistently over all endpoint pairs for a fixed initial state:

```text
Σ over B N(A,B) = (3+2+2+2)³ = 9³ = 729
```

Across all initial states:

```text
64 × 729 = 46,656
```

This establishes that the representation is many-to-one when projected onto endpoint pairs, while each full six-bit/six-trit configuration identifies a particular two-round route.

## 9. Example: two routes, same endpoints

For one local coordinate, start at T and finish at F.

Route 1:

```text
T --(+)--> B --(+)--> F
```

Route 2:

```text
T --(−)--> N --(−)--> F
```

Both routes have the same endpoints but different intermediate states and direction sequences.

For a three-coordinate SUBIT state, the same principle applies componentwise. Two different pairs of global transition triples may lead from the same initial SUBIT-64 state to the same final SUBIT-64 state while representing different intermediate global states or different coordinate-level routes.

## 10. Trajectory identity and composition

A two-round trajectory is ordered:

```text
τ = (T₁,T₂)
```

Its net displacement is:

```text
Dnet = T₁ + T₂  (componentwise mod 4)
```

The final endpoint depends only on Dnet because the displacement group Z₄³ is abelian. The intermediate state and route identity depend on the ordered pair (T₁,T₂).

Therefore:

- endpoint semantics are determined by the net displacement;
- trajectory semantics retain the ordered transition sequence;
- different trajectories may share endpoints;
- reversing, permuting, or otherwise changing the intermediate route must not be silently normalized away.

The fixed six-trit format represents exactly two transition rounds, including rounds in which one or more coordinates use the identity operator. It does not, by itself, represent arbitrary-length trajectories.

## 11. Graph interpretation

The 64 SUBIT-64 states are vertices of the global state graph.

A single synchronous transition round uses the strong product:

```text
C₄ ⊠ C₄ ⊠ C₄
```

Each state has 26 non-identity one-round neighbors and one identity outcome. The two-round SUBIT-TRIT records an ordered length-two walk, where identity transitions are permitted. A two-round record may therefore include a stationary step.

The asynchronous single-coordinate graph remains the Cartesian product:

```text
C₄ □ C₄ □ C₄
```

with degree 6. These are different transition modes and must not be conflated. The present SUBIT-TRIT format uses synchronous global rounds; an asynchronous trajectory encoding would require an explicit event/coordinate scheduling rule.

## 12. Relationship to Belnap-Dunn logic

The local bit-pairs retain the four Belnap-Dunn values:

```text
T=10, B=11, F=01, N=00
```

The cyclic order T→B→F→N→T is an additional transition structure selected by SUBIT-TRIT. It is not a logical connective and does not follow from Belnap's truth or knowledge orders.

The truth order, knowledge order, and SUBIT-TRIT cycle remain distinct structures. The transition signs do not encode logical affirmation/negation or monotonic changes in truth or knowledge.

## 13. Serialization

Minimal canonical serialization:

```text
[state6] | [T₁: trit3] | [T₂: trit3]
```

Example:

```text
010001 | +0− | −+0
```

The first six bits are parsed as the initial SUBIT-64 state. The next three trits are the first synchronous transition vector. The final three trits are the second synchronous transition vector.

The intermediate and final six-bit states are computed, not stored in the minimal encoding.

One possible machine encoding is:

```text
− = 0
0 = 1
+ = 2
```

This is a serialization convention only; implementations must preserve the semantic distinction among the three operators.

## 14. Verification requirements

An implementation is not verified until executable tests pass for at least:

- **V01 — Base compatibility:** all 64 canonical SUBIT-64 states remain unchanged.
- **V02 — Local transition table:** all 12 local source/operator cases match Section 3.
- **V03 — Cycle closure:** four repeated + or − steps return every local state to itself.
- **V04 — Inverse:** + followed by − and − followed by + restore every local state.
- **V05 — Half-turn:** two repeated same-direction steps reach the opposite cycle state.
- **V06 — Configuration count:** enumerate exactly 46,656 six-bit/six-trit configurations.
- **V07 — Endpoint count:** enumerate exactly 4,096 ordered endpoint pairs.
- **V08 — Multiplicity:** verify N(A,B)=3^(3−k)×2^k for every endpoint pair.
- **V09 — Multiplicity sum:** for every initial state, the counts over all 64 final states sum to 729.
- **V10 — Route distinction:** construct distinct trajectories with equal endpoint pairs and verify that their encodings remain distinct.
- **V11 — Round-trip:** decode each configuration to (A,M,B) and preserve its ordered transition triples on re-encoding.
- **V12 — Belnap separation:** do not implement transition operators as Belnap logical connectives.
- **V13 — Serialization:** parsing and serialization preserve all six bits and six trits.

No verification status is claimed until executable tests have actually been run.

## 15. Open research questions

1. Should a two-round trajectory always be the normative temporal interpretation, or should the two triples be treated more abstractly as ordered transition operators?
2. Should identity trits represent elapsed but stationary rounds, or merely an unchanged coordinate within a round?
3. What additional structure is required to encode variable-length trajectories?
4. Should asynchronous coordinate updates be represented by a separate encoding?
5. Which trajectory invariants are useful beyond endpoint displacement?
6. Can coordinate coupling be introduced without changing canonical SUBIT-64?
7. What formal relationship, if any, exists between SUBIT-TRIT and SUBIT-ALT1 or SUBIT-∞?

These questions remain open and are not silently resolved by this version.

## 16. Versioning and compatibility

SUBIT-TRIT v0.2.0 extends the v0.1.1 cyclic transition foundation with a dynamic-pair representation.

Compatibility rules:

- canonical SUBIT-64 remains unchanged;
- the local cyclic orientation remains T→B→F→N→T;
- primitive operators remain {−,0,+};
- v0.1.1's one-round state/operator model remains a valid lower-level transition primitive;
- v0.2.0 groups two ordered global transition rounds into one SUBIT-TRIT object;
- the six-trit route is not reduced to net displacement;
- no physical or empirical interpretation is implied.

## 17. Core statement

```text
SUBIT-64:
    A canonical state: 6 bits.

SUBIT-TRIT:
    A dynamic ordered pair of SUBIT-64 states:
    6 initial-state bits + 6 trajectory trits.

    The six trits encode two ordered global transition rounds.
    The final state is derived.
    Different routes may connect the same endpoint pair.
```

**SUBIT-TRIT is the dynamic pair itself, not merely an operator attached to a pair.**

---

**END OF SUBIT-TRIT v0.2.0 — DRAFT**
