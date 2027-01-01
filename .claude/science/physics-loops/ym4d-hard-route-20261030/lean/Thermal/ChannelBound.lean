import Thermal.ChannelShell

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

def ChannelTest (β : ℝ) (d : Fin V → ℕ) (r : ℝ) : Prop :=
  ∀ a : ℕ,
    ChannelCompare (channelLaw β V) (fun i f =>
      channelReads (fun x => d x = a+i) f ∧ (∫ z, f z ∂channelLaw β V) = 0) r

theorem channel_predictions {d : Fin V → ℕ} (hd : channelStep d)
    {a : ℕ} {f : C(ChannelSpace V,ℝ)} (hf : channelReads (fun x => d x ≤ a) f)
    (β : ℝ) (hv : 2 ≤ V) :
    let μ := channelLaw β V
    let h (i : ℕ) := channelMean (channelInside d (a+i)) β f
    ChannelNested μ h ∧ channelForm μ (h 0) (h 0) ≤ channelForm μ f f := by
  let μ := channelLaw β V
  let h (i : ℕ) := channelMean (channelInside d (a+i)) β f
  have : IsProbabilityMeasure μ := jointState_probability _ _ _ _ hv
  have he (i j : ℕ) (hij : i ≤ j) : channelForm μ (h i) (h j) = channelForm μ f (h j) := by
    apply channel_project
    intro z u hu
    apply channel_shell hd β (f := f) (a := a+j) (fun x y hx =>
      hf x y (fun k hk => hx k (by omega)))
    intro k hk
    exact hu k (by unfold channelInside; omega)
  constructor
  · intro i j hij
    exact (he i j hij).trans (he j j le_rfl).symm
  have hh := channel_pos μ ((1:ℝ) • h 0 - f)
  rw [channel_minus,← he 0 0 le_rfl] at hh
  change channelForm μ (h 0) (h 0) ≤ _
  linarith

theorem channel_bound {d : Fin V → ℕ} (hd : channelStep d) (hv : 2 ≤ V)
    {r : ℝ} (hr : 1 < r) (ht : ChannelTest β d r)
    {a : ℕ} {f g : C(ChannelSpace V,ℝ)} (hf : channelReads (fun x => d x ≤ a) f)
    (hf₀ : (∫ z, f z ∂channelLaw β V) = 0)
    {n : ℕ} (hg : channelReads (fun x => a+(n+2) ≤ d x) g) :
    let μ := channelLaw β V
    ((r-1)*r^(n+1))^2 * (channelForm μ f g)^2 ≤
      r * channelForm μ f f * channelForm μ g g := by
  let μ := channelLaw β V
  let h (i : ℕ) := channelMean (channelInside d (a+i)) β f
  have : IsProbabilityMeasure μ := jointState_probability _ _ _ _ hv
  obtain ⟨hn,hs⟩ := channel_predictions hd hf β hv
  have hcmp := ht a
  have hp := channel_stop (h := h) (fun i => ⟨channel_shell hd β
    (fun z u hu => hf z u fun k hk => hu k (by omega)),
    (channel_preserve _ f β).trans hf₀⟩) hn hcmp hr n
  have he : channelForm μ (h (n+2)) g = channelForm μ f g :=
    channel_project _ _ _ (fun z u hu => hg z u fun i hi => hu i (not_lt.mpr hi)) _
  change _ * (channelForm μ f g)^2 ≤ _
  rw [← he]
  refine (mul_le_mul_of_nonneg_left (channel_schwarz μ _ _) (sq_nonneg _)).trans ?_
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right
    (hp.trans (mul_le_mul_of_nonneg_left hs (by linarith))) (channel_pos μ g)

#print axioms channel_predictions
#print axioms channel_bound
end
end GapChain.Thermal
