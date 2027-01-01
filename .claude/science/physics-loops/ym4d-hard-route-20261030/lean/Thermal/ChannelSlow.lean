import Thermal.ChannelUpdate

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

theorem channel_sum_mean {b : ZMod V} {a n : ℕ} {P Q : C(ChannelSpace V,ℝ)}
    (hv : 2 ≤ V) (hs : ChannelSum (channelShellSpace β b a) n P Q) :
    (∫ z, P z ∂channelLaw β V) = 0 := by
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  induction hs with
  | first hf => exact hf.2
  | @step n P Q f hs hf w ih =>
    simp only [ContinuousMap.add_apply,ContinuousMap.smul_apply,smul_eq_mul]
    have hi : Integrable (fun z => w * f z) (channelLaw β V) :=
      ribbon_int (continuous_const.mul f.continuous)
    rw [integral_add (ribbon_int P.continuous) hi,integral_const_mul,ih,hf.2,mul_zero,add_zero]

def ChannelSlow (β : ℝ) (V : ℕ) (x : ℝ) : Prop :=
  ∃ (b : ZMod V) (a n : ℕ) (P Q : C(ChannelSpace V,ℝ)),
    ChannelSum (channelShellSpace β b a) n P Q ∧
    (∫ z, P z ∂channelLaw β V) = 0 ∧ 0 < channelForm (channelLaw β V) P P ∧
    channelForm (channelLaw β V) Q Q < x^2 * channelForm (channelLaw β V) P P ∧
    ∀ (π : Measure (ChannelSpace V × ChannelSpace V)) [IsFiniteMeasure π],
      ChannelMove β b π → channelEnergy π P < 2 * x^2 * channelForm (channelLaw β V) P P

theorem channel_slow {x : ℝ} (hv : 2 ≤ V) (h : ¬ChannelFloor β V x) :
    ChannelSlow β V x := by
  unfold ChannelFloor at h
  push Not at h
  obtain ⟨b,a,n,P,Q,hs,hh⟩ := h
  refine ⟨b,a,n,P,Q,hs,channel_sum_mean hv hs,?_,hh,?_⟩
  · by_contra! he
    exact hh.not_ge ((mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) he).trans (channel_pos _ Q))
  intro π hπ hm
  rw [mul_assoc]
  exact (channel_energy hs hm).trans_lt (mul_lt_mul_of_pos_left hh (by norm_num))

#print axioms channel_sum_mean
#print axioms channel_slow
end
end GapChain.Thermal
