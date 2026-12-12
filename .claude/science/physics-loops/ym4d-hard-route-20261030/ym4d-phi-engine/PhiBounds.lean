import Init

set_option autoImplicit false

namespace PhiEngine

/-- A finite sum of weighted, nonnegative integral coefficients. -/
def weighted (weight value : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => weighted weight value n + weight n * value n

/-- The finite weighting step in (1), after common denominators are cleared. -/
theorem weightedStep (weight before after : Nat → Nat) (factor count : Nat)
    (bound : ∀ k : Nat, after k ≤ factor * before k) :
    weighted weight after count ≤ factor * weighted weight before count := by
  induction count with
  | zero => simp [weighted]
  | succ k ih =>
    have termBound : weight k * after k ≤ weight k * (factor * before k) :=
      Nat.mul_le_mul_left (weight k) (bound k)
    simpa [weighted, Nat.mul_add, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
      using Nat.add_le_add ih termBound

/-- Positive denominators cleared in the scalar estimates preceding (1). -/
theorem transferConstants :
    20 * 288 ≤ 11 * (527 : Nat) ∧
    500 * 40 ≤ 41 * (489 : Nat) ∧
    41 * 12 < (500 : Nat) ∧
    8 + 4 * 4 + 2 * 16 + 64 = (120 : Nat) ∧
    11 * 120 = 66 * (20 : Nat) ∧
    66 * 41 ^ 2 < 70 * (40 : Nat) ^ 2 ∧
    16 * 70 = (1120 : Nat) ∧
    70 * 16 ^ 2 < 1200 * (15 : Nat) ∧
    10 * 1120 = 7 * (1600 : Nat) ∧
    4 * 1200 = 3 * (1600 : Nat) := by decide

/-- The four-coordinate interpolation and the frozen six-doubling margin. -/
theorem releaseConstants :
    17 ^ 3 ≤ 5 * (10 : Nat) ^ 3 ∧
    17 ^ 3 ≤ 15 * (7 : Nat) ^ 3 ∧
    2 * 7 ^ 2 < (10 : Nat) ^ 2 ∧
    16 * 7 * 15 = 7 * 3 * (80 : Nat) ∧
    2 ^ 6 = 2 * (32 : Nat) ∧
    256 ^ 4 = (2 : Nat) ^ 32 ∧
    162 < (256 - 1 : Nat) := by decide

/-- Bounds for the rooted face sets and chains of enclosing boxes in (6). -/
theorem geometryConstants :
    4 * (16 - 1 : Nat) = 60 ∧
    4 * 60 ≤ (256 : Nat) ∧
    4 * 3 ^ 4 ≤ (512 : Nat) ∧
    2 * 256 * 512 ^ 2 = (2 : Nat) ^ 27 ∧
    2 * 2 ^ 27 * 4 = (2 : Nat) ^ 30 := by decide

/-- The small interval, signed remainder and terminal interval in (9). -/
theorem budgets :
    6400 = 2 * (3200 : Nat) ∧
    6400 = 4 * (1600 : Nat) ∧
    51200 = 8 * (6400 : Nat) ∧
    1600 * (256 - 1 : Nat) < 81 * 256 ^ 4 := by decide

/-- Coarse exact comparisons used in both binary model screens. -/
theorem planeScreen :
    2 ^ 16 + 1 < (2 : Nat) ^ 17 ∧
    2 ^ 13 < (289 : Nat) ^ 3 ∧
    64 < (68 : Nat) ^ 2 ∧
    384 * 449 > (2 : Nat) ^ 16 + 1 ∧
    1600 < (2048 : Nat) ∧
    2 ^ 13 * 32 * (256 ^ 4 - 256 ^ 2 : Nat) >
      256 ^ 4 * (2 ^ 16 + 1) := by decide

#print axioms weightedStep
#print axioms transferConstants
#print axioms releaseConstants
#print axioms geometryConstants
#print axioms budgets
#print axioms planeScreen

end PhiEngine
