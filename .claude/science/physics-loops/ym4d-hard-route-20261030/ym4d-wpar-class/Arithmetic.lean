import Std

/-! Exact replay of the finite arithmetic in the written layer estimate.
Run with the lane's pinned Lean 4 toolchain. No compiled decision procedure.
-/

namespace WParClass

def cubic (x : Rat) : Rat := 4 * x ^ 3 - 3 * x
def cubicSlope (x : Rat) : Rat := 12 * x ^ 2 - 3

def spatialClasses : List Rat :=
  ([1 / 2, -1, 1 / 2] : List Rat).flatMap fun a =>
    ([1, -1 / 2, -1 / 2] : List Rat).map fun b => 3 - a - b

theorem classCounts :
    spatialClasses.count (3 / 2) = 2 ∧
    spatialClasses.count 3 = 5 ∧
    spatialClasses.count (9 / 2) = 2 ∧ spatialClasses.length = 9 := by
  decide +kernel

theorem poleData :
    ([3 / 2, 3, 9 / 2] : List Rat).map cubic = [9, 99, 351] ∧
    2 * cubicSlope (3 / 2) / 18 = 8 / 3 ∧
    5 * cubicSlope 3 / 18 = 175 / 6 ∧
    2 * cubicSlope (9 / 2) / 18 = 80 / 3 ∧
    (1 : Rat) + 27 / 9 * (-(1 / 12) + 6 / 576) = 25 / 32 := by
  decide +kernel

def covariance (u : Rat) : Rat :=
  25 / 32 + (8 / 3) / (9 - u) + (175 / 6) / (99 - u) + (80 / 3) / (351 - u)

theorem rootBracket :
    covariance 10 < 0 ∧ 0 < covariance 15 ∧
    (8 / 3 : Rat) + (175 / 6) / 84 ^ 2 + (80 / 3) / 336 ^ 2 < 4 := by
  decide +kernel

theorem taylorBudget :
    (486 * 64 + 4 * 512 : Nat) ≤ 2 ^ 16 ∧ 16 + 3 * 14 ≤ 60 ∧
    17 * 26 ≤ 512 ∧ 2 ^ 6 ≥ 60 ∧ 2 ^ 5 ≥ 30 := by
  decide +kernel

theorem exponents :
    (2 * 64 + 3 * 6 + 3 : Nat) = 149 ∧ 2 * 64 + 3 * 6 + 16 = 162 ∧
    2 * (162 + 1) = 326 ∧ 326 + 30 * 64 + 30 * 7 = 2456 ∧
    2456 = 1249 + 149 + 15 * 64 + 14 * 7 ∧ 2456 < 2800 ∧
    12 * 27 < 13 * 26 := by
  decide +kernel

#print axioms classCounts
#print axioms poleData
#print axioms rootBracket
#print axioms taylorBudget
#print axioms exponents

end WParClass
