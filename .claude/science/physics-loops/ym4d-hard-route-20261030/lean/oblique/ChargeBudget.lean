import ChargeTorque

/-! Rescale the operator bounds to the recurrence used by StressCharge.
The coefficient is uniform in the physical scale and iteration. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

local notation "cut" => StressCharge.band
def penalty (D : ℕ) := 4 * (3:ℝ)^(2*D)
def rotationCost (D : ℕ) (C : ℝ) := 2 * C * 8^5 * penalty D

theorem penalty_one (D : ℕ) : 1 ≤ penalty D := by
  unfold penalty
  exact one_le_mul_of_one_le_of_one_le (by norm_num) (one_le_pow₀ (by norm_num))

theorem rotationCost_pos (D : ℕ) {C : ℝ} (hc : 0 < C) : 0 < rotationCost D C := by
  unfold rotationCost penalty
  positivity

variable {F : Corners E} {C V : ℝ} {D j : ℕ}

omit [CompleteSpace H] in
theorem first (env : Envelope F D j V) :
    R j ^ 5 * F.N (cut j 0) ≤ R D * (R j ^ 5 * V) := by
  have r := R_pos j
  have e : 1 + R j * cut j 0 = 2 := by
    rw [StressCharge.band,show R 0 = 1 by simp [R]]
    field_simp
    ring
  have h := env _ (cut_pos j 0)
  rw [e] at h
  exact (mul_le_mul_of_nonneg_left h (pow_pos r 5).le).trans_eq
    (by rw [show R D = 2^D from rfl]; ring)

include hE in
theorem recurrence (hc : 0 ≤ C) (rot : Rotates T F D C)
    (env : Envelope F D j V) (i : ℕ) :
    R j ^ 5 * F.N (cut j (i+1)) ≤ rotationCost D C * (4^i)^5 *
      ((R j^5 * F.N (cut j i))^2 + (R j^5 * V)^2 / (4^i)^12) := by
  have r := R_pos j
  refine (mul_le_mul_of_nonneg_left (rotated hE hc rot env i)
    (pow_pos r 5).le).trans ?_
  let M := (R j ^ 5 * F.N (cut j i))^2
  let c := 2 * C * 8^5 * ((4:ℝ)^i)^5
  have p : c * M ≤ c * penalty D * M := by
    apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    exact le_mul_of_one_le_right (by unfold c; positivity) (penalty_one D)
  have q := add_le_add_left p
    (c * penalty D * ((R j ^ 5 * V)^2 / (4^i)^12))
  unfold c M penalty at q
  unfold cap radius tailCost rotationCost penalty
  exact le_trans (le_of_eq (by ring)) (q.trans_eq (by ring))

#print axioms first
#print axioms recurrence
end StressCharge.Wightman
