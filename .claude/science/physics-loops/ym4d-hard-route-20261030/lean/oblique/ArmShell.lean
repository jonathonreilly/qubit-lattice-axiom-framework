import ArmJet

/-! Estimate both orders at the time smoothing specified by D.
Only the estimate of the intermediate fields uses P. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation.Reserve
open StressCharge.Wightman
local notation "cut" => StressCharge.band

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {D P j : ℕ} {C V : ℝ}

variable {A B : Layer E} {L : ℝ} (hL : 0 ≤ L)
  (cost : Cost F A B L) (env : Envelope F P j V) (fit : 2*P+1 ≤ order D)

include hE hL cost env fit
theorem shell (i n : ℕ) (x y : H) :
    ‖ordered T A B D j i x y (level j i (n+1)) -
        ordered T A B D j i x y (level j i n)‖ ≤
      tailCost P i L V / R n * ‖x‖ * ‖y‖ := by
  have hu := cut_pos j (i+1)
  have h := level_gap j i n
  have t := level_step j i n
  have hv := (hu.trans h).trans_le t
  have m := (cost _ hv).trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (norm_nonneg _) (env _ hv) 2) hL)
  rw [mul_pow, ← pow_mul, mul_comm P 2] at m
  apply (pair_step hE A B hu.le h t (radius_pos j i) (order D) x y).trans
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  have r := radius_pos j i
  have d := sub_pos.mpr h
  rw [mul_assoc _ ‖A.op _‖]
  apply (mul_le_mul_of_nonneg_left m (by positivity)).trans
  unfold tailCost
  have t := separated j i n _ _ (by unfold order; omega) fit
  convert mul_le_mul_of_nonneg_left t (show 0 ≤ 2*L*V^2 by positivity) using 1 <;> ring

theorem summed (i n : ℕ) (x y : H) :
    ‖ordered T A B D j i x y (level j i n)‖ ≤ cap F P j i L V * ‖x‖ * ‖y‖ := by
  let z := fun m => ordered T A B D j i x y (level j i m)
  have u : ‖z 0‖ ≤ L * F.N (cut j i)^2 * ‖x‖ * ‖y‖ := by
    simp only [z,ordered,level_zero]
    exact (pair_bound hE _ _ _ _ (radius_pos j i) _ _ _).trans
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (cost _ (cut_pos j i))
        (norm_nonneg _)) (norm_nonneg _))
  have g : ∀ m, ‖z (m+1) - z m‖ ≤ tailCost P i L V * ‖x‖ * ‖y‖ / R m :=
    fun m => (shell hE hL cost env fit i m x y).trans_eq (by ring)
  exact (sum_dyadic (by unfold tailCost; positivity) u g n).trans_eq (by unfold cap; ring)

#print axioms shell
#print axioms summed
end StressCharge.Preparation.Reserve
