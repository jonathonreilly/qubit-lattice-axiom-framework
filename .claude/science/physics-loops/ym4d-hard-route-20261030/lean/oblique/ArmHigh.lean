import ArmReserve

/-! Zoom to any energy b. One shell starts at u = 2·2^n b
and ends at 2u. The ten powers in the numerator come from
two factors bounded by the fifth power of the energy. -/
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

open StressCharge.Wightman.Pulse
variable {a b c : ℝ}

theorem shell_factor (hb : 0 < b) (n D : ℕ) :
    (2/((2/b)*(height b n-b)))^(Wightman.order D) * (height b (n+1))^10 ≤
      (4*b)^10 / R n := by
  have g := R_pos n
  have z := R_ge_one n
  have t := sub_pos.mpr (height_gt hb n)
  have h : 2/((2/b)*(height b n-b)) ≤ 1/R n := by
    rw [div_le_div_iff₀ (by positivity) g,height]
    field_simp
    linarith only [z]
  have m : height b (n+1) = 4*b*R n := by rw [height,R_succ]; ring
  have k : R n ^ 11 ≤ R n ^ Wightman.order D :=
    pow_le_pow_right₀ z (by unfold Wightman.order; omega)
  rw [m]
  refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) h _)
    (by positivity)).trans ?_
  rw [one_div,inv_pow,inv_mul_le_iff₀ (by positivity),mul_pow]
  rw [← mul_div_assoc,le_div_iff₀ g,mul_assoc,← pow_succ]
  rw [mul_comm (R n ^ Wightman.order D)]
  exact mul_le_mul_of_nonneg_left k (by positivity)

variable {A B : Layer E} {L : ℝ} (hb : 0 < b) (hL : 0 ≤ L)
  (cost : Cost F A B L) (high : ∀ v, b ≤ v → F.N v ≤ c * v^5)

include hb hE hL cost high in
theorem high_step (n D : ℕ) (x y : H) :
    ‖pair T A B b (2/b) (Wightman.order D) x y (height b (n+1)) -
      pair T A B b (2/b) (Wightman.order D) x y (height b n)‖ ≤
      2*L*c^2*(4*b)^10/R n * ‖x‖ * ‖y‖ := by
  have g := height_gt hb n
  have p := height_gt hb (n+1)
  have t := (cost _ (hb.trans p)).trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (norm_nonneg _) (high _ p.le) 2) hL)
  rw [mul_pow,← pow_mul] at t
  apply (pair_step hE A B hb.le g (height_le hb n) (by positivity : 0 < 2/b)
    (Wightman.order D) x y).trans
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  have := sub_pos.mpr g
  rw [mul_assoc _ ‖A.op _‖]
  apply (mul_le_mul_of_nonneg_left t (by positivity)).trans
  convert mul_le_mul_of_nonneg_left (shell_factor hb n D)
    (show 0 ≤ 2*L*c^2 by positivity) using 1 <;> ring

#print axioms shell_factor
#print axioms high_step
end StressCharge.Preparation.Reserve
