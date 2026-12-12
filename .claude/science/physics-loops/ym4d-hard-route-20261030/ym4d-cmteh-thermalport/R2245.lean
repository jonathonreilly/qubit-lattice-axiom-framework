import Std

namespace R2245

-- Rational comparisons below have their positive denominators cleared.
theorem seedConstants :
    (70 : Nat) * 10 = 7 * 100 ∧ 70 * 100 ≤ (100 : Nat)^2 ∧ (7 : Nat) < 10 := by
  decide
#print axioms seedConstants

-- Two pressure differences, to the next cube and then to its double.
theorem pressureConstants :
    (16 : Nat)^2 = 256 ∧ (16 + 1) * 15 ≤ (256 : Nat) ∧
    (16 : Nat) * 2^4 * 1050 = 32 * (8 * 15 * 70) := by
  decide
#print axioms pressureConstants

-- The exponential estimate is used only in this range.
theorem purityConstants :
    (32 : Nat) * 2 < 1050 ∧ 2 * 32 = (64 : Nat) ∧ (64 : Nat) < 1050 := by
  decide
#print axioms purityConstants

-- Spatial centre characters for SU(2), and arities for a two-token word.
theorem counts :
    (2 : Nat)^3 = 8 ∧ 2 * 2 = (4 : Nat) ∧ 4 * 2 = (8 : Nat) ∧
    4 * 4 = (16 : Nat) ∧ 4 * 8 = (32 : Nat) := by
  decide
#print axioms counts

end R2245
