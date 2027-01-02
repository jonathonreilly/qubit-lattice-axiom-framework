import Thermal.RotateLimit
import Thermal.RotateExamples

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p d n : ℕ} {β : ℝ} {b : ZMod V} {k : ℕ} {G : C(ChannelSpace V,ℝ)}

theorem rotate_step (hv : 2 ≤ V) (hb : 0 ≤ β)
    (hg : channelShellSpace β b k 0 G) (hp : 24*β*d ≤ 2^p)
    (hT : ∀ g, (∫ z, g z ∂channelLaw β V) = 0 → RotateProbe n d β g G) :
    let g := channelMean (channelInside (channelRadius b) (k+1)) β G
    let B := channelForm (channelLaw β V)
    B g g ≤ 18 * (rotatePrice n p ^ d)^2 * (Real.exp 4 + Real.exp 1) * (B G G - B g g) := by
  have : NeZero V := ⟨by omega⟩
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  let D := channelInside (channelRadius b) (k+1)
  let g := channelMean D β G
  let μ := channelLaw β V
  let B := channelForm μ
  have hr : channelReads D G := fun z u he => hg.1 z u fun i hi => he i (by
    unfold D channelInside; omega)
  have he : channelReads (fun i => ¬ D i) g := by
    intro z u hi
    have hf : channelFill D z u = u := by
      funext i
      unfold channelFill
      split
      · rfl
      exact hi i (by assumption)
    exact ((channel_mean_fill D β G z u).symm.trans (congrArg g hf))
  have hz : (∫ z, g z ∂μ) = 0 := (channel_preserve D G β).trans hg.2
  have hx : B (g-G) (g-G) = B G G - B g g := by
    have eq : channelForm μ g g = channelForm μ G g := channel_project D G g he β
    unfold B
    rw [channel_sub,channel_comm μ g,channel_comm μ G,channel_sub,channel_sub,
      channel_comm μ g G,← eq]
    ring
  change B g g ≤ _ * (B G G - B g g)
  rcases (channel_pos μ g).eq_or_lt with heq|hpos
  · change 0 = B g g at heq
    rw [← heq,sub_zero]
    exact mul_nonneg (by positivity) (channel_pos ..)
  have ha := rotate_averaged hv hb (channel_motion β hr) hp (hT g hz) hpos
  dsimp only at ha
  rw [channel_noise_integral hv] at ha
  change B g g ≤ 9*(rotatePrice n p ^ d)^2 *
    (2*Real.exp 4*B (g-G) (g-G) + 2*Real.exp 1*(B G G - B g g)) at ha
  rw [hx] at ha
  linarith only [ha]

#print axioms rotate_step
end
end GapChain.Thermal
