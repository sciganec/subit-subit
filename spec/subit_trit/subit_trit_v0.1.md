# SUBIT-TRIT v0.1
## Cyclic Ternary Transition Operator — Specification

**Project:** SUBIT  
**Module:** `spec/subit_trit/`  
**Version:** 0.1.0  
**Status:** DRAFT · MATHEMATICAL FOUNDATION  
**Date:** 29 December 2026  
**Base:** SUBIT-64 / SUBIT v0.1  
**Principle:** DO NOT COLLAPSE — CONTEXTUALIZE

---

## 0. Purpose and scope

SUBIT-TRIT adds an oriented ternary transition operator to the canonical six-bit SUBIT state space.

For each two-bit coordinate, the operator selects one of three actions:

- `+` — move one step forward around the four-state cycle;
- `0` — remain in the current state;
- `−` — move one step backward around the cycle.

The four two-bit states are arranged in the oriented cycle:

```text
T → B → F → N → T
```

The reverse direction is:

```text
T → N → F → B → T
```

SUBIT-TRIT does not replace, modify, or redefine SUBIT-64. The canonical six-bit state encoding remains unchanged.

This specification defines the cyclic model. The earlier bit-toggle interpretation (toggle first bit / identity / toggle second bit) is a different transition model and is not part of this specification.

## 1. Compatibility with canonical SUBIT

The canonical architecture remains:

```text
SUBIT = WHO × WHERE × WHEN

WHO   = (b1,b2)
WHERE = (b3,b4)
WHEN  = (b5,b6)

S = {0,1}^6
|S| = 2^6 = 64
```

Canonical pair encodings:

```text
WHO:
ME   = 10
WE   = 11
YOU  = 01
THEY = 00

WHERE:
EAST  = 10
SOUTH = 11
WEST  = 01
NORTH = 00

WHEN:
SPRING = 10
SUMMER = 11
AUTUMN = 01
WINTER = 00
```

For the local transition geometry, the same four bit-pairs are assigned cycle positions:

```text
T = 10 = 0
B = 11 = 1
F = 01 = 2
N = 00 = 3
```

The cycle indices are an auxiliary coordinate for transition calculation. They do not replace the two-bit representation and do not impose a new numeric ordering on Belnap values.

## 2. Ternary transition alphabet

Define:

```text
D = {−, 0, +}
```

Operational meaning:

```text
+ = one forward step
0 = zero steps (identity)
− = one backward step
```

The signs specify orientation along the selected cycle. They do not mean logical affirmation/negation, improvement/deterioration, addition/removal of evidence, or a truth-value ordering.

The symbol `0` is an operator meaning “no transition”; it is not the Belnap state `N`.

## 3. Local cyclic transition function

Let the local state set be:

```text
Q = {T, B, F, N}
```

Define the cycle index:

```text
ι(T)=0
ι(B)=1
ι(F)=2
ι(N)=3
```

For a local state q and direction d, define:

```text
δ₂ : Q × D → Q

δ₂(q,+) = ι⁻¹((ι(q)+1) mod 4)
δ₂(q, 0) = q
δ₂(q,−) = ι⁻¹((ι(q)−1) mod 4)
```

Equivalently, the positive and negative transitions follow the directed cycle and its inverse.

### 3.1. Complete local transition table

| Source | `−` | `0` | `+` |
|---|---|---|---|
| T = 10 | N = 00 | T = 10 | B = 11 |
| B = 11 | T = 10 | B = 11 | F = 01 |
| F = 01 | B = 11 | F = 01 | N = 00 |
| N = 00 | F = 01 | N = 00 | T = 10 |

These transitions are normative for SUBIT-TRIT v0.1.0.

## 4. Local operator algebra

Represent the primitive operators by cycle displacements in `Z₄`:

```text
+ ↦ +1
0 ↦  0
− ↦ −1 ≡ 3 (mod 4)
```

The local transition operators satisfy:

**Identity**
```text
δ₂(q,0) = q
```

**Inverse**
```text
δ₂(δ₂(q,+),−) = q
δ₂(δ₂(q,−),+) = q
```

**Order**
```text
(+ )⁴ = 0
(− )⁴ = 0
(+ )² = (− )² = h
```

Here `h` is the derived half-turn operator:

```text
h: T ↔ F
   B ↔ N
```

The half-turn is not a primitive symbol in `D`. It is a composite transition obtained by applying the same direction twice.

Important consequences:

- `+` and `−` are mutually inverse.
- Neither `+` nor `−` is an involution.
- Two consecutive steps in the same direction reach the state opposite on the cycle.
- Four consecutive steps in the same direction return to the initial state.
- The primitive set `D` is not closed under composition.

The complete local cyclic operator group is `Z₄`; the primitive ternary alphabet selects three of its four elements.

## 5. Global SUBIT-TRIT architecture

A canonical SUBIT state is:

```text
S = (WHO, WHERE, WHEN)
```

A global direction vector is:

```text
d = (dWHO, dWHERE, dWHEN) ∈ D³
```

The global transition function is componentwise:

```text
Δ : S × D³ → S

Δ(S,d) = (
  δ₂(WHO,   dWHO),
  δ₂(WHERE, dWHERE),
  δ₂(WHEN,  dWHEN)
)
```

Canonical serialization:

```text
b1 b2 | b3 b4 | b5 b6 | d1 d2 d3
```

Example format:

```text
10 | 00 | 01 | + 0 −
```

The three local operators act independently in v0.1. Simultaneous application across WHO, WHERE, and WHEN is permitted. No coupling between coordinates is assumed.

## 6. Cardinality

The canonical state space contains:

```text
|S| = 4³ = 64
```

The primitive global direction space contains:

```text
|D³| = 3³ = 27
```

Therefore the number of source-state/operator configurations is:

```text
|S × D³| = 64 × 27 = 1728
```

For every source state, the 27 primitive direction vectors produce 27 distinct destination states. The state opposite to the source in any one local coordinate is not reachable by a single primitive local operator; it requires two same-direction steps.

The value 1728 counts source-state/operator pairs. It is not the cardinality of the static SUBIT state space, which remains 64.

## 7. Global geometry

Each local coordinate is a cycle graph `C₄`. The global static transition graph is their Cartesian product:

```text
C₄ □ C₄ □ C₄
```

Equivalently, its vertex set is the 64 canonical SUBIT states, with primitive edges connecting states that differ by one adjacent step in exactly one local cycle coordinate.

This graph is the three-dimensional discrete torus graph (the Cartesian product of three four-cycles). It is not the six-dimensional Boolean hypercube `Q₆` as a transition graph, even though both have 64 vertices: their edge structures differ.

A global direction vector may move one, two, or three coordinates simultaneously. Its number of nonzero components is the number of coordinates advanced by one cycle step in that simultaneous update. This is not always equal to the shortest-path distance between source and destination, because two or more steps in one coordinate can wrap around or reach the opposite cycle vertex.

For local cycle indices i and j, define cyclic distance:

```text
dC4(i,j) = min(|i−j|, 4−|i−j|)
```

The natural shortest-path distance on the global product graph is:

```text
dG(S,S') = dC4(WHO,WHO')
         + dC4(WHERE,WHERE')
         + dC4(WHEN,WHEN')
```

This metric is distinct from the six-bit Hamming distance. The two metrics must not be conflated.

## 8. Relationship to Belnap-Dunn four-valued logic

The four local states retain their Belnap-Dunn interpretation:

```text
T = 10
B = 11
F = 01
N = 00
```

The transition cycle traverses the four edges of the Belnap knowledge-lattice diamond:

```text
T — B
|   |
N — F
```

with the chosen orientation:

```text
T → B → F → N → T
```

This orientation is an additional structure imposed for SUBIT-TRIT. It is not a logical connective, a consequence of Belnap's logic, or an ordering intrinsic to the four truth values.

The knowledge order and truth order remain distinct from the cyclic transition relation.

In particular:

- `+` is not logical affirmation.
- `−` is not logical negation.
- `0` is not the logical value `N`.
- A transition operator is not a truth-functional connective.
- The cycle does not imply monotonic increase or decrease in knowledge.

The reverse orientation is equally definable mathematically. SUBIT-TRIT v0.1 chooses the orientation above as a convention.

## 9. Example of a global transition

Initial canonical state:

```text
010001
YOU / NORTH / AUTUMN
```

Apply:

```text
d = (+, 0, −)
```

WHO:

```text
YOU = 01
01 --(+)-> 00
THEY = 00
```

WHERE:

```text
NORTH = 00
00 --(0)-> 00
NORTH = 00
```

WHEN:

```text
AUTUMN = 01
01 --(−)-> 11
SUMMER = 11
```

Result:

```text
010001  →  000011

YOU / NORTH / AUTUMN
        →
THEY / NORTH / SUMMER
```

The example demonstrates a simultaneous global update using three independent local cycle operators. It does not alter the canonical meaning of any six-bit code.

## 10. Trajectories and repeated transitions

A trajectory is an ordered sequence of states generated by a sequence of global operators:

```text
S₀ --d₀--> S₁ --d₁--> S₂ --> ... --> Sₙ
```

The primitive direction alphabet is `D³`. A sequence of primitive operators may generate composite displacements that are not themselves primitive members of `D³`.

For each local coordinate, repeated transitions are calculated modulo four. Consequently, the full group generated by the three local cycles is:

```text
Z₄ × Z₄ × Z₄
```

This group contains 64 composite global displacements. The primitive direction set contains 27 of them: each coordinate is restricted to `−1`, `0`, or `+1`; the displacement `2` in any coordinate is composite, not primitive.

Trajectory analysis, orbit classification, temporal semantics, and coupling between coordinates are outside the normative scope of v0.1.

## 11. Relationship to SUBIT-ALT and SUBIT-∞

SUBIT-TRIT is an independent dynamic extension.

It does not redefine:

- SUBIT-64 or the canonical WHO / WHERE / WHEN encoding;
- SUBIT-ALT1;
- SUBIT-∞;
- established trigram or hexagram mappings.

SUBIT-ALT1 represents coordinate pairs through its own algebraic construction. SUBIT-TRIT defines oriented transitions on the four pair-states. Any equivalence, embedding, or homomorphism between these structures requires a separate proof and is not assumed here.

## 12. Machine representation

Human-readable direction symbols:

```text
− = backward one step
0 = identity
+ = forward one step
```

One possible machine encoding is:

```text
− = 0
0 = 1
+ = 2
```

This is a serialization convention only. Implementations must preserve the semantic distinction between the three operators.

A complete extended configuration may be serialized as:

```text
[state6]|[direction3]
```

Example:

```text
010001|+0−
```

The state component and transition component must be parsed independently.

## 13. Verification requirements

An implementation is not considered verified until the following tests pass:

- **V01 — Base compatibility:** all 64 canonical SUBIT states remain valid and unchanged.
- **V02 — Local transition table:** all 12 source/operator combinations match Section 3.1.
- **V03 — Cycle closure:** four successive `+` steps and four successive `−` steps return every local state to itself.
- **V04 — Inverse property:** `+` followed by `−`, and `−` followed by `+`, restore every local state.
- **V05 — Half-turn:** two successive `+` or two successive `−` steps produce the same opposite state.
- **V06 — Global cardinality:** exactly 1728 source-state/primitive-operator pairs exist.
- **V07 — Coordinate independence:** an operator on one coordinate does not alter the other two.
- **V08 — Product geometry:** primitive single-coordinate edges match the graph `C₄ □ C₄ □ C₄`.
- **V09 — Metric distinction:** cyclic product distance is tested separately from six-bit Hamming distance.
- **V10 — Belnap separation:** transition operators are not implemented as Belnap logical connectives.
- **V11 — Encoding round-trip:** serialization and deserialization preserve state and direction exactly.

No verification status is claimed until executable tests have actually been run.

## 14. Open research questions

1. What semantics, if any, should be assigned to the chosen orientation beyond its operational definition?
2. Can the cyclic operator be coupled across WHO, WHERE, and WHEN without violating base compatibility?
3. What trajectory invariants arise in `Z₄³`?
4. How should asynchronous transitions be represented alongside simultaneous updates?
5. Can a higher-order operator describe changes in direction or orientation?
6. What formal relationship, if any, exists between SUBIT-TRIT and SUBIT-ALT1?
7. Can the cyclic transition structure be integrated into SUBIT-OS as a native state-transition mechanism?

These are research questions, not established properties of v0.1.

## 15. Versioning and compatibility

Initial release:

```text
SUBIT-TRIT v0.1.0
STATUS: DRAFT
MATHEMATICAL FOUNDATION
NOT FORMALLY VERIFIED
```

Compatibility rules:

- SUBIT-64 remains immutable.
- Existing six-bit codes retain their canonical meanings.
- The cycle orientation is explicit and versioned.
- Primitive operators are distinguished from composite displacements.
- No physical correspondence or empirical law is implied.

## 16. Core statement

```text
SUBIT-64:
    Defines the semantic configuration.

SUBIT-TRIT:
    Defines oriented local transition operators.

SUBIT-DYNAMICS:
    Studies ordered trajectories of configurations.
```

A state describes a configuration. A transition operator specifies an admissible transformation. A trajectory describes the ordered evolution of configurations.

SUBIT-TRIT v0.1 introduces an oriented cyclic transition structure over the existing SUBIT state space while preserving the canonical six-bit architecture.

---

**END OF SUBIT-TRIT v0.1.0 — DRAFT**
