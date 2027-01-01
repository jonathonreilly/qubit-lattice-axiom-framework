import Thermal.ChannelMinor

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

def channelOffset {X : Type} [TopologicalSpace X] (f : C(X,ℝ)) (s : ℝ) : C(X,ℝ) :=
  ⟨fun z => f z * f z - 2*s*f z + s^2,by fun_prop⟩

theorem channel_offset (hv : 2 ≤ V) (β : ℝ) (f : C(ChannelSpace V,ℝ)) (s : ℝ)
    (hf : (∫ z, f z ∂channelLaw β V) = 0) :
    (∫ z, channelOffset f s z ∂channelLaw β V) = channelForm (channelLaw β V) f f + s^2 := by
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  have hi : Integrable (fun z => 2*s*f z) (channelLaw β V) :=
    (ribbon_int f.continuous).const_mul _
  have hj := channel_integrable (channelLaw β V) f f
  simp only [channelOffset,ContinuousMap.coe_mk]
  have hk : Integrable (fun z => f z * f z - 2*s*f z) (channelLaw β V) := hj.sub hi
  rw [integral_add hk (integrable_const _),integral_sub hj hi,integral_const_mul,hf]
  simp only [channelForm,mul_zero,sub_zero,integral_const,probReal_univ,one_smul]

theorem channel_offset_mean (D : Fin V → Prop) [DecidablePred D] (β : ℝ)
    (f : C(ChannelSpace V,ℝ)) (s : ℝ) (z : ChannelSpace V) :
    channelMean D β (channelOffset f s) z =
      channelMean D β (f*f) z - 2*s*channelMean D β f z + s^2 := by
  have he : channelIntegral D β (channelOffset f s) z =
      channelIntegral D β (f*f) z - 2*s*channelIntegral D β f z + s^2*channelIntegral D β 1 z := by
    have h₁ := (channel_weight_int D β z 1).const_mul (s^2)
    have h₂ := (channel_weight_int D β z f).const_mul (2*s)
    have h₃ := channel_weight_int D β z (f*f)
    unfold channelIntegral
    rw [← integral_const_mul,← integral_const_mul,← integral_sub h₃ h₂]
    erw [← integral_add (h₃.sub h₂) h₁]
    apply integral_congr_ae
    filter_upwards with y
    simp only [channelOffset,ContinuousMap.coe_mk,ContinuousMap.mul_apply,ContinuousMap.one_apply,Pi.sub_apply]
    ring
  simp only [channelMean,ContinuousMap.coe_mk,he]
  have hpos := channel_mass_pos D β z
  field_simp

#print axioms channel_offset
#print axioms channel_offset_mean
end
end GapChain.Thermal
