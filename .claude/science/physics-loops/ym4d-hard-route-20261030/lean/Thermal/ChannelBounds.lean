import Thermal.ChannelQuadratic
import Thermal.ChannelRelay

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {b : ZMod V} {k : ℕ} {q : ℝ} {P G : C(ChannelSpace V,ℝ)}

theorem channel_both (hv : 2 ≤ V) (hq : 0 < q) (hl : q ≤ 1)
    (h : ChannelStepBound β V q) {a n : ℕ} {Q : C(ChannelSpace V,ℝ)}
    (hs : ChannelSum (channelShellSpace β b a) n P Q) :
    let B := channelForm (channelLaw β V)
    ∃ (G H : C(ChannelSpace V,ℝ)) (Y : ℝ),
      ChannelRelay β b (a+n) P G ∧ ChannelRelay β b (a+n) Q H ∧
      (1-q)*(B P P + q * B G G) ≤ (1+q)*Y ∧
      (1-q)*Y ≤ (1+q)*(B Q Q - q * B H H) := by
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  dsimp only
  induction hs with
  | @first f hf =>
    have hr : ChannelRelay β b (a+0) f f := ⟨hf,fun _ _ => rfl⟩
    refine ⟨f,f,channelForm (channelLaw β V) f f,hr,hr,?_,?_⟩
    · linarith only [mul_nonneg (show 0 ≤ q*(1+q) by positivity)
        (channel_pos (channelLaw β V) f)]
    · linarith only [mul_nonneg (mul_nonneg hq.le (sub_nonneg.mpr hl))
        (channel_pos (channelLaw β V) f)]
  | @step n P Q f hs hf w ih =>
    obtain ⟨G,H,Y,hP,hQ,h₁,h₂⟩ := ih
    obtain ⟨U,hU,hu⟩ := channel_relay hv h hP
    obtain ⟨T,hT,ht⟩ := channel_relay hv h hQ
    obtain ⟨hp,hr,_⟩ := channel_attach hv hU (f := f) hf w
    obtain ⟨he,_,hs'⟩ := channel_attach hv hT (f := f) hf w
    refine ⟨_,_,Y+w^2*channelForm (channelLaw β V) f f,hr,hs',?_,?_⟩
    · linarith only [h₁,channel_forward hq hl hu hp w]
    · linarith only [h₂,channel_backward hq hl ht he w]

theorem channel_step_floor (hv : 2 ≤ V) (hq : 0 < q) (hl : q ≤ 1)
    (h : ChannelStepBound β V q) : ChannelFloor β V ((1-q)/(1+q)) := by
  intro b a n P Q hs
  obtain ⟨G,H,Y,_,_,hu,hv'⟩ := channel_both hv hq hl h hs
  have hp := channel_pos (channelLaw β V) G
  have hh := channel_pos (channelLaw β V) H
  have h₁ : (1-q)*channelForm (channelLaw β V) P P ≤ (1+q)*Y := by
    linarith only [hu,mul_nonneg (mul_nonneg (sub_nonneg.mpr hl) hq.le) hp]
  have h₂ : (1-q)*Y ≤ (1+q)*channelForm (channelLaw β V) Q Q := by
    linarith only [hv',mul_nonneg (show 0 ≤ (1+q)*q by positivity) hh]
  rw [div_pow,div_mul_eq_mul_div,div_le_iff₀ (by positivity)]
  linarith only [mul_le_mul_of_nonneg_left h₁ (sub_nonneg.mpr hl),
    mul_le_mul_of_nonneg_left h₂ (show 0 ≤ 1+q by positivity)]

#print axioms channel_both
#print axioms channel_step_floor
end
end GapChain.Thermal
