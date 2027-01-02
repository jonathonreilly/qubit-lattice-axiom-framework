import Lean

namespace BoundsCheck

theorem faces : 4 * 3 / 2 = (6 : Nat) ∧ 2 * (4 - 1) = (6 : Nat) ∧
    3 * 6 = (18 : Nat) ∧ 2 * 4 = (8 : Nat) := by
  decide +kernel
#print axioms faces

theorem charts : 2 * 4 = (8 : Nat) ∧ 9 + 4/2 = (11 : Nat) ∧
    8 + 11 = (19 : Nat) ∧ 19 < (21 : Nat) ∧
    4 + 3 * 21 = (67 : Nat) ∧ 4 + 2 * 21 = (46 : Nat) ∧
    67 + 2 < (200 : Nat) / 2 ∧ 46 + 2 < (200 : Nat) ∧
    4 + 2 ≤ (9 - 8) * (8 : Nat) ∧ 4 + 16 < (200 : Nat) / 2 ∧
    (21 - 8) * 2 > (4 + 2 : Nat) := by
  decide +kernel
#print axioms charts

theorem noise :
    (1 : Rat)/200 * (1/4) * (1/2) = 1/1600 ∧
    (1 : Rat)/3200 - 1/1600 = -(1/3200) ∧
    (1 : Rat)/2 * 3 = 3/2 ∧ (1 : Rat)/2 * (1/3200) = 1/6400 := by
  decide +kernel
#print axioms noise

end BoundsCheck
