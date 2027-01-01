import Thermal.ChannelParity

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

/-- A stationary one-step law. Either parity may be chosen, even
depending on the configuration. Only continuous marginal tests
are needed in the proof. -/
def ChannelMove (β : ℝ) (b : ZMod V) (π : Measure (ChannelSpace V × ChannelSpace V)) :=
  (∀ᵐ z ∂π, ∃ p, channelParity b p z.1 z.2) ∧
  ∀ f : C(ChannelSpace V,ℝ),
    (∫ z, f z.1 ∂π) = (∫ z, f z ∂channelLaw β V) ∧
    (∫ z, f z.2 ∂π) = (∫ z, f z ∂channelLaw β V)

def channelEnergy (π : Measure (ChannelSpace V × ChannelSpace V))
    (P : C(ChannelSpace V,ℝ)) := (∫ z, (P z.1 - P z.2)^2 ∂π)/2

theorem channel_energy {b : ZMod V} {a n : ℕ} {P Q : C(ChannelSpace V,ℝ)}
    (hs : ChannelSum (channelShellSpace β b a) n P Q)
    {π : Measure (ChannelSpace V × ChannelSpace V)} [IsFiniteMeasure π]
    (hm : ChannelMove β b π) :
    channelEnergy π P ≤ 2 * channelForm (channelLaw β V) Q Q := by
  have hl : Continuous (fun z : ChannelSpace V × ChannelSpace V => Q z.1) :=
    Q.continuous.comp continuous_fst
  have hr : Continuous (fun z : ChannelSpace V × ChannelSpace V => Q z.2) :=
    Q.continuous.comp continuous_snd
  have he : (∫ z, (P z.1 - P z.2)^2 ∂π) ≤
      ∫ z, 2 * (Q z.1 * Q z.1 + Q z.2 * Q z.2) ∂π := by
    exact integral_mono_ae (ribbon_int (by fun_prop))
      (ribbon_int (continuous_const.mul ((hl.mul hl).add (hr.mul hr))))
      (hm.1.mono fun _ h => channel_jump hs h)
  have hd : (∫ z, Q z.1 * Q z.1 ∂π) = channelForm (channelLaw β V) Q Q := (hm.2 (Q*Q)).1
  have hu : (∫ z, Q z.2 * Q z.2 ∂π) = channelForm (channelLaw β V) Q Q := (hm.2 (Q*Q)).2
  have hl' : Integrable (fun z => Q z.1 * Q z.1) π := ribbon_int (hl.mul hl)
  have hr' : Integrable (fun z => Q z.2 * Q z.2) π := ribbon_int (hr.mul hr)
  rw [integral_const_mul, integral_add hl' hr',hd,hu] at he
  unfold channelEnergy
  linarith

#print axioms channel_energy
end
end GapChain.Thermal
