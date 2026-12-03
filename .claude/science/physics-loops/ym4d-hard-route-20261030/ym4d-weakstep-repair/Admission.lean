import Init

set_option autoImplicit false
set_option maxRecDepth 8192

namespace WeakStepRepair

-- Lean 4.36.0 replay. These statements concern natural numbers only.
-- The release hypotheses and the real ceiling argument are supplied in the note.
def leastSide : Nat := 11 * 2 ^ 12 * 625 + 1

def leastRange : Nat := 64 * leastSide + 2 ^ 16

-- Every triple satisfying the three displayed geometry clauses has r at least leastRange.
theorem rangeLowerBound (J L r : Nat) (hJ : 625 ≤ J)
    (hL : 11 * 2 ^ 12 * J < L) (hr : 64 * L + 2 ^ 16 ≤ r) :
    leastRange ≤ r := by
  have hprod : 11 * 2 ^ 12 * 625 ≤ 11 * 2 ^ 12 * J :=
    Nat.mul_le_mul_left (11 * 2 ^ 12) hJ
  have hside : leastSide ≤ L := Nat.succ_le_of_lt (Nat.lt_of_le_of_lt hprod hL)
  exact Nat.le_trans (Nat.add_le_add_right (Nat.mul_le_mul_left 64 hside) (2 ^ 16)) hr

-- The integer base and both strict binary bounds on its hundredth power.
theorem exactBase : leastRange - 1 = 1802305599 := by decide

theorem lowerPower : (2 : Nat) ^ 3074 < (leastRange - 1) ^ 100 := by decide

theorem upperPower : (leastRange - 1) ^ 100 < (2 : Nat) ^ 3075 := by decide

-- Lower range bases in the two additional interface types, at their relaxed inputs.
theorem movesBase : (2 : Nat) ^ 32 < 2 ^ 20 * (4096 + 1) - 1 := by decide

theorem energyBase : (2 : Nat) ^ 29 < 2 ^ 14 * 2 ^ 15 + 2 ^ 11 * 2 ^ 5 + 2 ^ 20 - 1 := by
  decide

#print axioms rangeLowerBound
#print axioms exactBase
#print axioms lowerPower
#print axioms upperPower
#print axioms movesBase
#print axioms energyBase

end WeakStepRepair
