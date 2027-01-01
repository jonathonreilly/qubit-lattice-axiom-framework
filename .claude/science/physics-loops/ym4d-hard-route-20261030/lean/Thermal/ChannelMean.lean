import Thermal.ChannelSwap
import Thermal.ChannelTrain

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ}
abbrev ChannelSpace (V : ℕ) := JointSlice (fun _ => V) (Fin V)
abbrev channelLaw (β : ℝ) (V : ℕ) := jointState (fun _ => V) β zeroFlux zeroFlux
abbrev channelHaar (V : ℕ) := jointHaar (fun _ => V) (Fin V)
abbrev channelWeight (β : ℝ) (V : ℕ) :=
  jointDensity (n := fun _ => V) (finRotate V).symm β zeroFlux (closingCut zeroFlux)

def channelIntegral (D : Fin V → Prop) [DecidablePred D]
    (β : ℝ) (f : C(ChannelSpace V,ℝ)) (z : ChannelSpace V) :=
  ∫ y, channelWeight β V (channelFill D z y) * f (channelFill D z y) ∂channelHaar V

variable (D : Fin V → Prop) [DecidablePred D] (β : ℝ)

theorem channel_integral_cont (f : C(ChannelSpace V,ℝ)) :
    Continuous (channelIntegral D β f) := by
  have hc := ((continuous_jointDensity (n := fun _ => V) (finRotate V).symm β
    zeroFlux (closingCut zeroFlux)).mul f.continuous).comp (channel_fill_cont D)
  unfold channelIntegral
  simpa only [Measure.restrict_univ] using
    continuous_parametric_integral_of_continuous (μ := channelHaar V)
      (f := fun z y => channelWeight β V (channelFill D z y) * f (channelFill D z y))
      hc (isCompact_univ : IsCompact (Set.univ : Set (ChannelSpace V)))

theorem channel_mass_pos (z : ChannelSpace V) : 0 < channelIntegral D β 1 z := by
  have hc : Continuous (fun y => channelWeight β V (channelFill D z y)) :=
    (continuous_jointDensity ..).comp ((channel_fill_cont D).comp (continuous_const.prodMk continuous_id))
  simp only [channelIntegral,ContinuousMap.one_apply,mul_one]
  exact integral_pos_of_integrable_nonneg_nonzero (x := z) hc (ribbon_int hc)
    (fun _ => (jointDensity_pos ..).le) (jointDensity_pos ..).ne'

def channelMean (f : C(ChannelSpace V,ℝ)) : C(ChannelSpace V,ℝ) :=
  ⟨fun z => channelIntegral D β f z / channelIntegral D β 1 z,
    (channel_integral_cont D β f).div (channel_integral_cont D β 1)
      fun z => (channel_mass_pos D β z).ne'⟩

def channelReads (S : Fin V → Prop) (f : C(ChannelSpace V,ℝ)) :=
  ∀ z u : ChannelSpace V, (∀ i, S i → z i = u i) → f z = f u

theorem channel_mean_fill (f : C(ChannelSpace V,ℝ)) (z u : ChannelSpace V) :
    channelMean D β f (channelFill D z u) = channelMean D β f z := by
  have h (y) : channelFill D (channelFill D z u) y = channelFill D z y := by
    funext i
    unfold channelFill
    split <;> rfl
  simp only [channelMean,ContinuousMap.coe_mk,channelIntegral,h]

theorem channel_unnormalized (f : C(ChannelSpace V,ℝ)) :
    (∫ z, channelIntegral D β f z ∂channelHaar V) =
    ∫ z, channelWeight β V z * f z ∂channelHaar V :=
  channel_haar D ⟨_, (continuous_jointDensity ..).mul f.continuous⟩

#print axioms channel_integral_cont
#print axioms channel_mass_pos
#print axioms channel_mean_fill
#print axioms channel_unnormalized
end
end GapChain.Thermal
