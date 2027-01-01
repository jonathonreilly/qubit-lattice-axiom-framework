import Thermal.ChannelMoment

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {D : Fin V → Prop} [DecidablePred D]

def channelPdf (D : Fin V → Prop) [DecidablePred D] (β : ℝ)
    (z : ChannelSpace V) : C(ChannelSpace V,ℝ) :=
  ⟨fun y => channelWeight β V (channelFill D z y) / channelIntegral D β 1 z,
    ((continuous_jointDensity ..).comp
      ((channel_fill_cont D).comp (continuous_const.prodMk continuous_id))).div_const _⟩

theorem channel_pdf_pos (D : Fin V → Prop) [DecidablePred D] (β : ℝ)
    (z y : ChannelSpace V) : 0 < channelPdf D β z y :=
  div_pos (jointDensity_pos ..) (channel_mass_pos D β z)

theorem channel_pdf (β : ℝ) {f : C(ChannelSpace V,ℝ)} (hf : channelReads D f)
    (z : ChannelSpace V) :
    channelForm (channelHaar V) (channelPdf D β z) f = channelMean D β f z := by
  have he (y : ChannelSpace V) : f y = f (channelFill D z y) :=
    hf _ _ (fun i hi => by simp [channelFill,hi])
  simp only [channelForm,channelPdf,ContinuousMap.coe_mk,channelMean,div_mul_eq_mul_div,
    integral_div]
  congr 1
  unfold channelIntegral
  refine integral_congr_ae (ae_of_all _ fun y => ?_)
  dsimp only
  rw [he y]

theorem channel_pdf_one (D : Fin V → Prop) [DecidablePred D] (β : ℝ)
    (z : ChannelSpace V) : channelForm (channelHaar V) (channelPdf D β z) 1 = 1 := by
  rw [channel_pdf β (fun _ _ _ => rfl)]
  exact div_self (channel_mass_pos D β z).ne'

def channelScore (D : Fin V → Prop) [DecidablePred D] (β : ℝ) (z u : ChannelSpace V) :
    C(ChannelSpace V,ℝ) :=
  ⟨fun y => (channelPdf D β u y - channelPdf D β z y) / Real.sqrt (channelPdf D β z y),
    ((channelPdf D β u).continuous.sub (channelPdf D β z).continuous).div
      (channelPdf D β z).continuous.sqrt fun y =>
        (Real.sqrt_pos.2 (channel_pdf_pos D β z y)).ne'⟩

def channelError (D : Fin V → Prop) [DecidablePred D] (β : ℝ) (z : ChannelSpace V)
    (f : C(ChannelSpace V,ℝ)) : C(ChannelSpace V,ℝ) :=
  ⟨fun y => Real.sqrt (channelPdf D β z y) * (f y - channelMean D β f z),
    (channelPdf D β z).continuous.sqrt.mul (f.continuous.sub continuous_const)⟩

#print axioms channel_pdf_pos
#print axioms channel_pdf
#print axioms channel_pdf_one
end
end GapChain.Thermal
