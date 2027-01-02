import Init

/- Optional kernel replay of scalar identities in the row 2059 hand proofs.
   The statements concern integers only. -/
namespace Skeleton2059

/-- Clear the positive denominator in the side-enlargement bound. -/
theorem sideFactor (q : Nat) (hq : 3 ≤ q) : 2 * q + 3 ≤ 3 * q := by
  omega

/-- Integer constants in the thermal power bound. -/
theorem thermalConstants :
    3 ^ 3 = 27 ∧ 71 ^ 2 = 5041 ∧ 5041 + 1 = 5042 ∧
    71 < 2 ^ 7 ∧ 14 + 1 < 256 := by decide

/-- Successive signed continuants for the G₂ and F₄ Cartan matrices. -/
theorem pathDeterminants :
    (2 : Int) * 2 - 3 = 1 ∧
    (2 : Int) * 2 - 1 * 1 = 3 ∧
    (2 : Int) * 3 - 2 * 2 = 2 ∧
    (2 : Int) * 2 - 1 * 3 = 1 := by decide

/-- The E₈ central Schur complement after the arm denominators are cleared. -/
theorem exceptionalArmDeterminant :
    (2 : Int) * 3 * 5 * 2 - 3 * 5 - 2 * 2 * 5 - 4 * 2 * 3 = 1 := by decide

#print axioms sideFactor
#print axioms thermalConstants
#print axioms pathDeterminants
#print axioms exceptionalArmDeterminant

end Skeleton2059
