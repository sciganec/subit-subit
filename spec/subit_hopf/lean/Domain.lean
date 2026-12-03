/-!
SUBIT-HOPF v0.2 — Discrete Domain and Gray Mapping
Targets: HF-LEAN-001, HF-LEAN-002
Pure Lean 4 core (no Mathlib dependency).
-/

namespace SubitHopf

/-- HF-LEAN-001: Discrete domain D = Z_4 x Z_4 x Z_4 (64 states). -/
structure SubitState where
  w : Fin 4
  p : Fin 4
  t : Fin 4
  deriving DecidableEq, Repr

/-- Two-bit Gray word. -/
abbrev Gray2 := Bool × Bool

/-- HF-LEAN-002: Gray ordering 00 -> 0, 10 -> 1, 11 -> 2, 01 -> 3. -/
def grayToFin4 : Gray2 → Fin 4
  | (false, false) => 0
  | (true,  false) => 1
  | (true,  true)  => 2
  | (false, true)  => 3

def fin4ToGray : Fin 4 → Gray2
  | ⟨0, _⟩ => (false, false)
  | ⟨1, _⟩ => (true,  false)
  | ⟨2, _⟩ => (true,  true)
  | ⟨3, _⟩ => (false, true)

theorem gray_roundtrip_left (g : Gray2) : fin4ToGray (grayToFin4 g) = g := by
  cases g with
  | mk b1 b2 => cases b1 <;> cases b2 <;> rfl

theorem gray_roundtrip_right (x : Fin 4) : grayToFin4 (fin4ToGray x) = x := by
  fin_cases x <;> rfl

end SubitHopf
