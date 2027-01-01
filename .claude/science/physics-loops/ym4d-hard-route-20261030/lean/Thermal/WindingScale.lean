import Thermal.WindingBound
import Thermal.LogVolume
import Thermal.BoxLimit

/-! Individual slow ratios on growing boxes. All constants are
independent of the coupling, the side and the target rate. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps Filter
noncomputable section

theorem top_volume {β : ℝ} (hb : 0 < β) (hl : 1 ≤ Real.log β)
    {L : ℕ} (hL : 3 ≤ L) :
    Real.exp (-(352 * (L:ℝ)^3 * Real.log β)) ≤ ‖transfer β (cube L)‖ := by
  have hv : (cube L).Valid := ⟨hL,hL,hL⟩
  have hβ : 1 ≤ β :=
    le_trans (show (1:ℝ) ≤ Real.exp 1 by linarith [Real.add_one_le_exp 1])
      ((Real.le_log_iff_exp_le hb).mp hl)
  let B := (torusData β hb).spectrum (cube L)
  have he : B.top = ‖transfer β (cube L)‖ := by
    unfold B
    rw [torusData_spectrum β hb _ hv]
    exact (transfer_boxSpectrum β hb _ hv).choose_spec.1
  rw [← he,← Real.le_log_iff_exp_le B.top_pos]
  apply ge_of_tendsto B.log_weight_limit
  filter_upwards [eventually_ge_atTop 3] with t ht
  unfold B
  rw [torusData_weight _ _ _ hv ht,le_div_iff₀ (by
    exact_mod_cast (show 0 < t by omega) : (0:ℝ) < t)]
  refine le_trans ?_ (volume_log hβ hl _ _)
  simp only [sites,cube,Nat.cast_mul]
  exact le_of_eq (by ring)

theorem winding_ratio :
    ∃ K : ℝ, 1 ≤ K ∧ ∀ L : ℕ, 3 ≤ L → ∀ β : ℝ, ∀ hb : 0 < β,
      1 ≤ Real.log β → ∀ r : ℝ, 0 < r → r ≤ 1 →
      K * (L:ℝ)^2 * Real.log β ≤ β*r →
      ∃ i, Real.exp (-r) < ((torusData β hb).spectrum (cube L)).ratio i := by
  obtain ⟨C,hC,h⟩ := winding_price
  refine ⟨706*C+1,by linarith,?_⟩
  intro L hL β hb hl r hr hu hk
  have hp : (3:ℝ) ≤ L := by exact_mod_cast hL
  have h₀ : (0:ℝ) < L := by linarith
  have hh : 0 < Real.log β := by linarith
  have ht : 1 ≤ (L:ℝ)^3 * Real.log β :=
    one_le_mul_of_one_le_of_one_le (one_le_pow₀ (by linarith)) hl
  have hq : Real.exp (-r) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  have he : r ≤ 2*(1-Real.exp (-r)) := by
    have hx := mul_le_mul_of_nonneg_right (Real.add_one_le_exp r) (Real.exp_pos (-r)).le
    rw [← Real.exp_add,add_neg_cancel,Real.exp_zero] at hx
    linarith only [hx,mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hq.le)]
  by_contra! hf
  have hw := h L hL β hb _ _ (Real.exp_pos _).le hq hf (by positivity) (top_volume hb hl hL)
  linarith only [hw,mul_le_mul_of_nonneg_left ht hC.le,
    mul_le_mul_of_nonneg_left he (mul_pos hb h₀).le,mul_le_mul_of_nonneg_right hk h₀.le,ht]

theorem winding_gap :
    ∃ K : ℝ, 1 ≤ K ∧ ∀ L : ℕ, 3 ≤ L → ∀ β : ℝ, ∀ hb : 0 < β,
      1 ≤ Real.log β → ∀ r : ℝ, 0 < r → r ≤ 1 →
      K * (L:ℝ)^2 * Real.log β ≤ β*r →
      0 < ((torusData β hb).spectrum (cube L)).gap ∧
        ((torusData β hb).spectrum (cube L)).gap < (r:EReal) := by
  obtain ⟨K,hk,h⟩ := winding_ratio
  exact ⟨K,hk,fun L hL β hb hl r hr hu hx =>
    gap_of_ratio ⟨hL,hL,hL⟩ hb (h L hL β hb hl r hr hu hx)⟩

#print axioms top_volume
#print axioms winding_ratio
#print axioms winding_gap
end
end GapChain.Thermal
