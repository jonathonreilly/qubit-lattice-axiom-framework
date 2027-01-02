import Thermal.RotateSeparation
import Thermal.ChannelResult

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {β t : ℝ} {V d p : ℕ}

def RotateSlow (d : ℕ) (a R β : ℝ) (V : ℕ) (t : ℝ) :=
  ∃ (b : ZMod V) (k : ℕ) (G : C(ChannelSpace V,ℝ)), channelShellSpace β b k 0 G ∧
    let D := channelInside (channelRadius b) (k+1)
    let g := channelMean D β G
    let H := channelNoise D β G
    let B := channelForm (channelLaw β V)
    let δ := Real.exp (2*t)-1
    channelShellSpace β b (k+1) 0 g ∧ 0 < B g g ∧ ChannelMajorant D β g H ∧
    (∫ z, H z ∂channelLaw β V) < δ * B g g ∧
    RotateFar d a δ β g ∧ RotateSeparate d a δ β g ∧
    ∀ n : ℕ, (1+(n:ℝ))^(4*d) * a ≤ 1 →
      ∀ T : C(ChannelSpace V,ℝ), RotateProbe n d β g T →
        R * δ * B g g < B (g-T) (g-T)

theorem rotate_predict (hv : 2 ≤ V) (hb : 0 ≤ β) (ht : 0 < t)
    (hp : 24*β*d ≤ 2^p) {a R : ℝ}
    (hc : ∀ n : ℕ, (1+(n:ℝ))^(4*d) * a ≤ 1 →
      32 * (Real.exp (2*t)-1) * rotateCost n d p ≤ 1 ∧
      48*Real.exp 4*(rotatePrice n p ^ d)^2 * (R * (Real.exp (2*t)-1)) ≤ 1)
    (hn : ¬ChannelStepBound β V (Real.exp (-t))) : RotateSlow d a R β V t := by
  have : NeZero V := ⟨by omega⟩
  unfold ChannelStepBound at hn
  push Not at hn
  obtain ⟨b,k,G,hg,hbad⟩ := hn
  let D := channelInside (channelRadius b) (k+1)
  let g := channelMean D β G
  let B := channelForm (channelLaw β V)
  have hs : channelShellSpace β b (k+1) 0 g := by
    refine ⟨channel_shell (channel_radius_step b) β ?_,(channel_preserve _ _ _).trans hg.2⟩
    intro z u he
    exact hg.1 z u fun i hi => he i (by omega)
  have hr : channelReads D G := fun z u he => hg.1 z u fun i hi => he i (by
    unfold D channelInside; omega)
  have hh := channel_motion β hr
  have hbad : Real.exp (-t)^2 * B G G < B g g := lt_of_not_ge hbad
  have hpos : 0 < B g g :=
    lt_of_le_of_lt (mul_nonneg (sq_nonneg _) (channel_pos ..)) hbad
  have hδ : 0 ≤ Real.exp (2*t)-1 := sub_nonneg.mpr (Real.one_le_exp_iff.mpr (by positivity))
  have hl : (∫ z, channelNoise D β G z ∂channelLaw β V) < (Real.exp (2*t)-1)*B g g := by
    rw [channel_noise_integral hv]
    change B G G - B g g < _
    have h := mul_lt_mul_of_pos_left hbad (Real.exp_pos (2*t))
    rw [← mul_assoc,sq,← Real.exp_add,← Real.exp_add,show 2*t+(-t + -t) = 0 by ring,
      Real.exp_zero,one_mul] at h
    linarith only [h]
  have he (n : ℕ) (ha : (1+(n:ℝ))^(4*d) * a ≤ 1)
      (T : C(ChannelSpace V,ℝ)) (hT : RotateProbe n d β g T) :=
    rotate_separation hv hb hh hp (hc n ha).1 hT hpos hl
  refine ⟨b,k,G,hg,hs,hpos,hh,hl,rotate_far hv hb hδ hh hs.2 hl hp (fun n h => (hc n h).1),
    ⟨p,hp,fun n h => ⟨(hc n h).1,he n h⟩⟩,?_⟩
  intro n ha T hT
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ 48*Real.exp 4*(rotatePrice n p ^ d)^2 by positivity)
  rw [← mul_assoc]
  exact lt_of_le_of_lt (mul_le_of_le_one_left hpos.le (hc n ha).2) (he n ha T hT)

#print axioms rotate_predict
end
end GapChain.Thermal
