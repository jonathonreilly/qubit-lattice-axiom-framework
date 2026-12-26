import Init

/- Optional exact checks for row 2072. The transfer, group, and frame
   arguments are hand proofs. The arithmetic below uses kernel reduction. -/
namespace Exit2072

/-- n = 4 and the one-plane area multiplier is 1/d. Clear the positive
    denominator in 2^(-90) < lower <= upper < 2^(-87) for the cubic defect. -/
def guideEnclosure (d : Nat) : Prop :=
  d ^ 16 < 2 ^ 90 * (16 ^ 2 * (256 ^ 4 - 256 ^ 2)) ∧
  2 ^ 87 * (16 ^ 2 * 256 ^ 4) < d ^ 16 - 1

instance (d : Nat) : Decidable (guideEnclosure d) := by
  unfold guideEnclosure
  infer_instance

theorem guideIntervals : guideEnclosure 258 ∧ guideEnclosure 257 := by decide

/-- H = 32 d / (d-1)^2 in the preregistered test. -/
theorem stiffnessThreshold :
    8 * 32 * 258 ≤ (258 - 1 : Nat) ^ 2 ∧
    (257 - 1 : Nat) ^ 2 < 8 * 32 * 257 := by decide

private theorem labelCost (j : Nat) : j * 3 ≤ j * (j + 2) := by
  cases j with
  | zero => decide
  | succ j =>
    exact Nat.mul_le_mul_left (j + 1) (by omega)

/-- The charged SU(2) pair in (1), with the denominator three cleared. -/
theorem permittedChargeCost (l m : Nat) (hn : 0 < l + m)
    (he : ∃ k : Nat, l + m = 2 * k) :
    6 ≤ l * (l + 2) + m * (m + 2) := by
  obtain ⟨k, hk⟩ := he
  have hl := labelCost l
  have hm := labelCost m
  omega

theorem faceConstants :
    4 * (16 - 1 : Nat) = 60 ∧ 4 * 60 ≤ (256 : Nat) ∧
    512 * (4 * 256) = (2 ^ 19 : Nat) := by decide

/-- 2 q^4 (4 n)^2 /(4 n^2)^16 = 32 / n^30; evaluate only the constants. -/
theorem pairedConstants :
    2 * 256 ^ 4 * 4 ^ 2 = 32 * (4 ^ 16 : Nat) ∧
    32 * 2 ^ 55 = (4 ^ 30 : Nat) := by decide

/-- The two error budgets are strictly inside the preselected seed tolerance. -/
theorem margins :
    2 ^ 55 + 8 < 8 * (2 ^ 55 : Nat) ∧
    5 * 2 ^ 22 + 8 < 8 * (2 ^ 22 : Nat) ∧
    2 * 81 < (256 - 1 : Nat) := by decide

/-- The column budget in (14), and the volume factor in (15). -/
theorem blockConstants :
    16 * 2 ≤ (63 : Nat) ∧ 8 * 770 < (2 ^ 13 : Nat) ∧
    16 < (2 ^ 13 : Nat) ∧
    128 * 256 ^ 4 * 4 ^ 8 = (2 ^ 55 : Nat) := by decide

#print axioms guideIntervals
#print axioms stiffnessThreshold
#print axioms permittedChargeCost
#print axioms faceConstants
#print axioms pairedConstants
#print axioms margins
#print axioms blockConstants

end Exit2072
