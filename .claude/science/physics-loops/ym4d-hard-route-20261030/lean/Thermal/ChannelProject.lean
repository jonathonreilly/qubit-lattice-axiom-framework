import Thermal.ChannelMean

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ}

theorem channel_law_eval (β : ℝ) (f : C(ChannelSpace V,ℝ)) :
    (∫ z, f z ∂channelLaw β V) =
      (∫ z, channelWeight β V z * f z ∂channelHaar V) /
      (∫ z, channelWeight β V z ∂channelHaar V) := by
  rw [channelLaw,jointState,integral_tilted]
  simp only [Real.exp_log (jointDensity_pos ..),smul_eq_mul,div_mul_eq_mul_div,integral_div]

theorem channel_project (D : Fin V → Prop) [DecidablePred D]
    (f g : C(ChannelSpace V,ℝ)) (hg : channelReads (fun i => ¬ D i) g) (β : ℝ) :
    channelForm (channelLaw β V) (channelMean D β f) g = channelForm (channelLaw β V) f g := by
  change (∫ z, (channelMean D β f * g) z ∂channelLaw β V) = ∫ z, (f*g) z ∂channelLaw β V
  rw [channel_law_eval,channel_law_eval,← channel_unnormalized D,← channel_unnormalized D β (f*g)]
  congr 1
  apply integral_congr_ae
  filter_upwards with z
  have h (y) : g (channelFill D z y) = g z :=
    hg _ _ (fun i hi => by simp [channelFill,hi])
  simp only [channelIntegral,ContinuousMap.mul_apply,channel_mean_fill,h,← mul_assoc,
    integral_mul_const]
  have hh : (∫ y, channelWeight β V (channelFill D z y) ∂channelHaar V) =
      channelIntegral D β 1 z := by simp [channelIntegral]
  rw [hh]
  change channelIntegral D β 1 z * (channelIntegral D β f z / channelIntegral D β 1 z) * g z =
    channelIntegral D β f z * g z
  rw [mul_div_cancel₀ _ (channel_mass_pos D β z).ne']

theorem channel_preserve (D : Fin V → Prop) [DecidablePred D]
    (f : C(ChannelSpace V,ℝ)) (β : ℝ) :
    (∫ z, channelMean D β f z ∂channelLaw β V) = ∫ z, f z ∂channelLaw β V := by
  simpa only [channelForm,ContinuousMap.one_apply,mul_one] using
    channel_project D f 1 (fun _ _ _ => rfl) β

#print axioms channel_law_eval
#print axioms channel_project
#print axioms channel_preserve
end
end GapChain.Thermal
