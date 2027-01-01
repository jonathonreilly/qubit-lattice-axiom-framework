import Thermal.ChannelPDF

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {D : Fin V → Prop} [DecidablePred D]

theorem channel_difference (β : ℝ) {f : C(ChannelSpace V,ℝ)} (hf : channelReads D f)
    (z u : ChannelSpace V) :
    channelForm (channelHaar V) (channelScore D β z u) (channelError D β z f) =
      channelMean D β f u - channelMean D β f z := by
  let t := channelMean D β f z
  have he : channelForm (channelHaar V) (channelScore D β z u) (channelError D β z f) =
      channelForm (channelHaar V) (channelPdf D β u - channelPdf D β z)
        (f - t • (1 : C(ChannelSpace V,ℝ))) := by
    refine integral_congr_ae (ae_of_all _ fun y => ?_)
    simp only [channelScore,channelError,ContinuousMap.coe_mk,ContinuousMap.sub_apply,
      ContinuousMap.smul_apply,ContinuousMap.one_apply,smul_eq_mul,mul_one]
    rw [← mul_assoc,div_mul_cancel₀ _ (Real.sqrt_pos.2 (channel_pdf_pos D β z y)).ne']
  rw [he,channel_comm,channel_sub,channel_smul,channel_comm _ f,channel_comm _ 1,
    channel_sub,channel_sub,channel_pdf_one,channel_pdf_one,channel_pdf β hf,channel_pdf β hf]
  ring

def channelNoise (D : Fin V → Prop) [DecidablePred D] (β : ℝ) (f : C(ChannelSpace V,ℝ)) :=
  channelMean D β (f*f) - channelMean D β f * channelMean D β f

theorem channel_noise (β : ℝ) {f : C(ChannelSpace V,ℝ)} (hf : channelReads D f)
    (z : ChannelSpace V) :
    channelForm (channelHaar V) (channelError D β z f) (channelError D β z f) =
      channelNoise D β f z := by
  let t := channelMean D β f z
  have ho : channelReads D (channelOffset f t) := by
    intro x y h
    simp only [channelOffset,ContinuousMap.coe_mk,hf x y h]
  have he : channelForm (channelHaar V) (channelError D β z f) (channelError D β z f) =
      channelForm (channelHaar V) (channelPdf D β z) (channelOffset f t) := by
    refine integral_congr_ae (ae_of_all _ fun y => ?_)
    simp only [channelError,channelOffset,ContinuousMap.coe_mk,t]
    rw [← sq,mul_pow,Real.sq_sqrt (channel_pdf_pos D β z y).le]
    ring
  rw [he,channel_pdf β ho,channel_offset_mean]
  simp only [channelNoise,ContinuousMap.sub_apply,ContinuousMap.mul_apply,t]
  ring

theorem channel_noise_integral (hv : 2 ≤ V) (D : Fin V → Prop) [DecidablePred D]
    (β : ℝ) (f : C(ChannelSpace V,ℝ)) :
    (∫ z, channelNoise D β f z ∂channelLaw β V) = channelForm (channelLaw β V) f f -
      channelForm (channelLaw β V) (channelMean D β f) (channelMean D β f) := by
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  simp only [channelNoise,ContinuousMap.sub_apply,ContinuousMap.mul_apply]
  rw [integral_sub (ribbon_int (channelMean D β (f*f)).continuous)
    (channel_integrable _ _ _),channel_preserve]
  rfl

#print axioms channel_difference
#print axioms channel_noise
#print axioms channel_noise_integral
end
end GapChain.Thermal
