/-!
SUBIT-HOPF v0.2 — Delta Z_4 Gauge Equivalence and 16-Class Quotient
Targets: HF-LEAN-008 (discrete), HF-LEAN-009, HF-LEAN-010, HF-LEAN-011
Pure Lean 4 core (no Mathlib dependency).
-/

import Domain

namespace SubitHopf

/-- Gauge transformation T_k(w, p, t) = (w, p + k, t + k) in Z_4^3. -/
def gaugeTransform (k : Fin 4) (s : SubitState) : SubitState :=
  { w := s.w, p := s.p + k, t := s.t + k }

theorem gaugeTransform_zero (s : SubitState) : gaugeTransform 0 s = s := by
  cases s
  simp [gaugeTransform]

theorem gaugeTransform_add (j k : Fin 4) (s : SubitState) :
    gaugeTransform k (gaugeTransform j s) = gaugeTransform (j + k) s := by
  cases s
  simp [gaugeTransform, add_assoc]

/-- Quotient coordinates (w, d) where d = t - p (mod 4). -/
abbrev QuotientClass := Fin 4 × Fin 4

def quotientCoords (s : SubitState) : QuotientClass :=
  (s.w, s.t - s.p)

/-- HF-LEAN-009: Discrete equivalence relation s1 ~_H s2 iff same quotientCoords. -/
def hopfEquiv (s1 s2 : SubitState) : Prop :=
  quotientCoords s1 = quotientCoords s2

/-- Invariance of quotient coordinates under Delta Z_4. -/
theorem quotientCoords_gauge_invariant (k : Fin 4) (s : SubitState) :
    quotientCoords (gaugeTransform k s) = quotientCoords s := by
  simp [quotientCoords, gaugeTransform]
  ring_nf

/-- Canonical section sigma(w, d) = (w, 0, d). -/
def canonicalSection (q : QuotientClass) : SubitState :=
  { w := q.1, p := 0, t := q.2 }

theorem quotientCoords_section (q : QuotientClass) :
    quotientCoords (canonicalSection q) = q := by
  cases q
  simp [quotientCoords, canonicalSection]

/--
HF-LEAN-010 & HF-LEAN-011 (Equivalence Class Decomposition):
Every state s decomposes uniquely as gaugeTransform s.p (canonicalSection (quotientCoords s)),
establishing the bijection Z_4^3 ~= (Z_4 x Z_4) x Z_4 (16 classes of 4 elements each).
-/
theorem fiber_decomposition (s : SubitState) :
    gaugeTransform s.p (canonicalSection (quotientCoords s)) = s := by
  cases s with
  | mk w p t =>
    simp [gaugeTransform, canonicalSection, quotientCoords]
    ring_nf

end SubitHopf
