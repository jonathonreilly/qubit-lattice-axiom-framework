import Thermal.ShellCount

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V a N : ℕ} {β t : ℝ} {b : ZMod V}
  {G : ℕ → C(ChannelSpace V,ℝ)}

def ShellLoss (d : ℕ) (A β t : ℝ) (b : ZMod V) (a : ℕ)
    (G : ℕ → C(ChannelSpace V,ℝ)) (i : ℕ) :=
  let D := channelInside (channelRadius b) (a+i+1)
  let g := G (i+1)
  let H := channelNoise D β (G i)
  let δ := Real.exp (2*t)-1
  0 < shellSize β G (i+1) ∧ ChannelMajorant D β g H ∧
    (∫ z, H z ∂channelLaw β V) < δ * shellSize β G (i+1) ∧
    RotateFar d A δ β g ∧ RotateSeparate d A δ β g

theorem shell_loss (hv : 2 ≤ V) (hb : 0 ≤ β) (ht : 0 < t)
    {p d : ℕ} {A : ℝ} (hp : 24*β*d ≤ 2^p)
    (hc : ∀ n : ℕ, (1+(n:ℝ))^(4*d) * A ≤ 1 →
      32 * (Real.exp (2*t)-1) * rotateCost n d p ≤ 1)
    (h : ShellRun β b a G) (i : ℕ) (hi : shellPaid β t G i = 0) :
    ShellLoss d A β t b a G i := by
  have : NeZero V := ⟨by omega⟩
  have hbad : Real.exp (-t)^2 * shellSize β G i < shellSize β G (i+1) := by
    unfold shellPaid at hi
    split at hi
    · contradiction
    exact lt_of_not_ge (by assumption)
  have hpos : 0 < shellSize β G (i+1) :=
    lt_of_le_of_lt (mul_nonneg (sq_nonneg _) (channel_pos ..)) hbad
  let D := channelInside (channelRadius b) (a+i+1)
  have hr : channelReads D (G i) := fun z u he => (h i).1.1 z u fun j hj => he j (by
    unfold D channelInside; omega)
  have hh : ChannelMajorant D β (G (i+1)) (channelNoise D β (G i)) := by
    rw [(h i).2]
    exact channel_motion β hr
  have hl : (∫ z, channelNoise D β (G i) z ∂channelLaw β V) <
      (Real.exp (2*t)-1)*shellSize β G (i+1) := by
    have he := channel_noise_integral hv D β (G i)
    unfold D at he
    rw [← (h i).2] at he
    rw [he]
    change shellSize β G i - shellSize β G (i+1) < _
    have h' := mul_lt_mul_of_pos_left hbad (Real.exp_pos (2*t))
    rw [← mul_assoc,sq,← Real.exp_add,← Real.exp_add,show 2*t+(-t + -t) = 0 by ring,
      Real.exp_zero,one_mul] at h'
    linarith only [h']
  have hδ : 0 ≤ Real.exp (2*t)-1 := sub_nonneg.mpr (Real.one_le_exp_iff.mpr (by positivity))
  exact ⟨hpos,hh,hl,rotate_far hv hb hδ hh (h (i+1)).1.2 hl hp hc,
    p,hp,fun n hn => ⟨hc n hn,fun _ hT => rotate_separation hv hb hh hp (hc n hn) hT hpos hl⟩⟩

#print axioms shell_loss
end
end GapChain.Thermal
