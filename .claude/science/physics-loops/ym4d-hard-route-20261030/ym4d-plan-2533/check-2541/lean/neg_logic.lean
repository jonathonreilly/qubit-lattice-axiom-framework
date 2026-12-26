/- Negative control for Logic2541: the shift of U taken as s U0 instead of 2 s U0. Must be rejected. -/
open Lean.Grind in
theorem wrongShift {R : Type} [CommRing R] (U0 V0 Ub s U2 F2 V2 : R)
    (h1 : F2 - V2 = s * V0) (h2 : U2 = Ub + s * U0) :
    U2 * V0 + 2 * (V2 - F2) * U0 = Ub * V0 := by
  grind
