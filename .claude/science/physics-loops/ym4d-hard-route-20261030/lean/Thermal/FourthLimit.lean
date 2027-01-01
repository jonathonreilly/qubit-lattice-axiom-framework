import Thermal.FourthRate

/-! The leading coefficient at strong coupling for the large-volume
pressure rate, taking the volume limit first. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter Topology
noncomputable section

theorem fourth_log {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) :
    4*(-Real.log β) - Real.log fourthMax ≤ best (torusData β hb) ∧
    best (torusData β hb) ≤ 4*(-Real.log β) - Real.log fourthMin := by
  obtain ⟨hl,hh⟩ := fourth_order hb hu
  have hx := (Real.log_le_iff_le_exp (mul_pos fourth_constants.1 (pow_pos hb 4))).mpr hl
  have hy := (Real.le_log_iff_exp_le (mul_pos fourth_constants.2 (pow_pos hb 4))).mpr hh
  rw [Real.log_mul fourth_constants.1.ne' (by positivity),Real.log_pow] at hx
  rw [Real.log_mul fourth_constants.2.ne' (by positivity),Real.log_pow] at hy
  push_cast at hx hy
  constructor <;> linarith only [hx,hy]

theorem fourth_limit {b : ℕ → ℝ} (hb : ∀ j, 0 < b j) (ht : Tendsto b atTop (𝓝 0)) :
    Tendsto (fun j => best (torusData (b j) (hb j)) / (-Real.log (b j))) atTop (𝓝 4) := by
  have hx : Tendsto b atTop (𝓝[>] 0) := tendsto_inf.mpr
    ⟨ht,tendsto_principal.mpr (Eventually.of_forall hb)⟩
  have h := Real.tendsto_log_nhdsGT_zero.comp hx
  have hd : Tendsto (fun j => -Real.log (b j)) atTop atTop := by
    refine tendsto_atTop.mpr fun c => ?_
    filter_upwards [h.eventually (eventually_le_atBot (-c))] with j hj
    exact le_neg.mpr hj
  have he (a : ℝ) : Tendsto (fun j => 4-Real.log a / (-Real.log (b j))) atTop (𝓝 4) := by
    simpa using (tendsto_const_nhds (x := (4:ℝ))).sub (hd.const_div_atTop (Real.log a))
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' (he fourthMax) (he fourthMin)
  · filter_upwards [ht.eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1/63)),
      hd.eventually (eventually_gt_atTop 0)] with j hj hp
    have hh := div_le_div_of_nonneg_right (fourth_log (hb j) hj.le).1 hp.le
    rwa [sub_div,mul_div_cancel_right₀ _ hp.ne'] at hh
  · filter_upwards [ht.eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1/63)),
      hd.eventually (eventually_gt_atTop 0)] with j hj hp
    have hh := div_le_div_of_nonneg_right (fourth_log (hb j) hj.le).2 hp.le
    rwa [sub_div,mul_div_cancel_right₀ _ hp.ne'] at hh

#print axioms fourth_log
#print axioms fourth_limit
end
end GapChain.Thermal
