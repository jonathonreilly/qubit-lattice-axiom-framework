import Thermal.ChannelMoment

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {D : Fin V → Prop} [DecidablePred D] {c : ℝ}

theorem channel_minor_point (hv : 2 ≤ V) (h : ChannelRatio D β c) (hc : c < 1)
    {f : C(ChannelSpace V,ℝ)} (hr : channelReads D f)
    (hf : (∫ z, f z ∂channelLaw β V) = 0) (z : ChannelSpace V) :
    channelMean D β f z * channelMean D β f z ≤
      (1-c)*(channelMean D β (f*f) z - c * channelForm (channelLaw β V) f f) := by
  let s := channelMean D β f z / (1-c)
  have he : s * (1-c) = channelMean D β f z := div_mul_cancel₀ _ (sub_pos.mpr hc).ne'
  have hp : channelReads D (channelOffset f s) := by
    intro u y hy
    simp only [channelOffset,ContinuousMap.coe_mk,hr _ _ hy]
  have ht : ∀ u, 0 ≤ channelOffset f s u := by
    intro u
    simp only [channelOffset,ContinuousMap.coe_mk]
    nlinarith only [sq_nonneg (f u - s)]
  have hh := channel_minor hv h hp ht z
  rw [channel_offset hv _ _ _ hf,channel_offset_mean,← he] at hh
  rw [← he]
  linarith only [mul_le_mul_of_nonneg_left hh (sub_nonneg.mpr hc.le)]

theorem channel_minor_predict (hv : 2 ≤ V) (h : ChannelRatio D β c) (hc : c < 1)
    {f : C(ChannelSpace V,ℝ)} (hr : channelReads D f)
    (hf : (∫ z, f z ∂channelLaw β V) = 0) :
    channelForm (channelLaw β V) (channelMean D β f) (channelMean D β f) ≤
      (1-c)^2 * channelForm (channelLaw β V) f f := by
  let μ := channelLaw β V
  have : IsProbabilityMeasure μ := jointState_probability _ _ _ _ hv
  have hi : Integrable (fun z => channelMean D β (f*f) z) μ :=
    ribbon_int (channelMean D β (f*f)).continuous
  have hj : Integrable (fun _ => c * channelForm μ f f) μ := integrable_const _
  have hh := integral_mono (channel_integrable μ _ _)
    ((hi.sub hj).const_mul (1-c)) (channel_minor_point hv h hc hr hf)
  change _ ≤ ∫ z, (1-c)*(channelMean D β (f*f) z - c * channelForm μ f f) ∂μ at hh
  rw [integral_const_mul,integral_sub hi hj,channel_preserve,integral_const,
    probReal_univ,one_smul] at hh
  change channelForm μ _ _ ≤ (1-c)* (channelForm μ f f - c * channelForm μ f f) at hh
  change _ ≤ (1-c)^2 * channelForm μ f f
  exact hh.trans_eq (by ring)

#print axioms channel_minor_point
#print axioms channel_minor_predict
end
end GapChain.Thermal
