import Thermal.ChannelProject

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {D : Fin V → Prop} [DecidablePred D] {c : ℝ}

def ChannelRatio (D : Fin V → Prop) [DecidablePred D] (β c : ℝ) :=
  ∀ z u y w : ChannelSpace V,
    let W := channelWeight β V
    let F := channelFill (n := fun _ => V) D
    c * (W (F z w) * W (F u y)) ≤ W (F z y) * W (F u w)

theorem channel_weight_int (D : Fin V → Prop) [DecidablePred D] (β : ℝ)
    (z : ChannelSpace V) (g : C(ChannelSpace V,ℝ)) :
    Integrable (fun y => channelWeight β V (channelFill D z y) * g (channelFill D z y))
      (channelHaar V) :=
  ribbon_int (((continuous_jointDensity ..).mul g.continuous).comp
    ((channel_fill_cont D).comp (continuous_const.prodMk continuous_id)))

theorem channel_minor_pair (h : ChannelRatio D β c) {g : C(ChannelSpace V,ℝ)}
    (hr : channelReads D g) (hp : ∀ z, 0 ≤ g z) (z u : ChannelSpace V) :
    c * channelMean D β g u ≤ channelMean D β g z := by
  let W := channelWeight β V
  let M := channelIntegral D β 1
  let F := channelFill (n := fun _ => V) D
  have hm (x) : M x = (∫ y, W (F x y) ∂channelHaar V) := by
    simp only [M,channelIntegral,ContinuousMap.one_apply,mul_one,W,F]
  have hi (x) : Integrable (fun y => W (F x y)) (channelHaar V) := by
    simpa only [ContinuousMap.one_apply,mul_one] using channel_weight_int D β x 1
  have hh (y) : (c * M z) * W (F u y) ≤ W (F z y) * M u := by
    rw [hm,hm,← integral_const_mul,← integral_mul_const,← integral_const_mul]
    refine integral_mono (((hi z).const_mul c).mul_const _) ((hi u).const_mul _) ?_
    intro w
    dsimp only
    rw [mul_assoc]
    exact h z u y w
  change c * (channelIntegral D β g u / M u) ≤ channelIntegral D β g z / M z
  rw [← mul_div_assoc,div_le_div_iff₀ (channel_mass_pos D β u) (channel_mass_pos D β z),
    mul_right_comm c]
  unfold channelIntegral
  rw [← integral_const_mul,← integral_mul_const]
  refine integral_mono ((channel_weight_int D β u g).const_mul _)
    ((channel_weight_int D β z g).mul_const _) ?_
  intro y
  have he : g (F u y) = g (F z y) := hr _ _ fun i h' => by simp [F,channelFill,h']
  change c * M z * (W (F u y) * g (F u y)) ≤ W (F z y) * g (F z y) * M u
  rw [he,← mul_assoc,mul_right_comm _ (g _)]
  exact mul_le_mul_of_nonneg_right (hh y) (hp _)

theorem channel_minor (hv : 2 ≤ V) (h : ChannelRatio D β c) {g : C(ChannelSpace V,ℝ)}
    (hr : channelReads D g) (hp : ∀ z, 0 ≤ g z) (z : ChannelSpace V) :
    c * (∫ u, g u ∂channelLaw β V) ≤ channelMean D β g z := by
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  rw [← channel_preserve D g β,← integral_const_mul]
  have hh : (∫ u, c * channelMean D β g u ∂channelLaw β V) ≤
      ∫ _ : ChannelSpace V, channelMean D β g z ∂channelLaw β V :=
    integral_mono ((ribbon_int (channelMean D β g).continuous).const_mul _)
      (integrable_const _) (channel_minor_pair h hr hp z)
  simpa only [integral_const,probReal_univ,one_smul] using hh

#print axioms channel_weight_int
#print axioms channel_minor_pair
#print axioms channel_minor
end
end GapChain.Thermal
