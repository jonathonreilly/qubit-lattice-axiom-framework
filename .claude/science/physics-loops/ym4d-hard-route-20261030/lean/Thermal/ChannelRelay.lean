import Thermal.ChannelScale

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {b : ZMod V} {k : ℕ} {q : ℝ} {P G : C(ChannelSpace V,ℝ)}

/-- The current shell statistic G gives all pairings of P against
the rest of the cylinder, including that shell. -/
def ChannelRelay (β : ℝ) (b : ZMod V) (k : ℕ) (P G : C(ChannelSpace V,ℝ)) :=
  channelShellSpace β b k 0 G ∧ ∀ g : C(ChannelSpace V,ℝ),
    channelReads (fun i => k ≤ channelRadius b i) g →
    channelForm (channelLaw β V) P g = channelForm (channelLaw β V) G g

def ChannelStepBound (β : ℝ) (V : ℕ) (q : ℝ) :=
  ∀ (b : ZMod V) (k : ℕ) (G : C(ChannelSpace V,ℝ)), channelShellSpace β b k 0 G →
    let U := channelMean (channelInside (channelRadius b) (k+1)) β G
    channelForm (channelLaw β V) U U ≤ q^2 * channelForm (channelLaw β V) G G

theorem channel_relay (hv : 2 ≤ V) (h : ChannelStepBound β V q)
    (hg : ChannelRelay β b k P G) :
    ∃ U, ChannelRelay β b (k+1) P U ∧
      channelForm (channelLaw β V) U U ≤ q^2 * channelForm (channelLaw β V) G G := by
  have : NeZero V := ⟨by omega⟩
  refine ⟨_,⟨⟨channel_shell (channel_radius_step b) β ?_,(channel_preserve _ G β).trans hg.1.2⟩,
    ?_⟩,h b k G hg.1⟩
  · intro z u he
    exact hg.1.1 z u fun i hi => he i (by omega)
  intro g he
  rw [hg.2 g (fun z u hu => he z u fun i hi => hu i (by omega))]
  exact (channel_project _ _ _ (fun z u hu =>
    he z u fun i hi => hu i (not_lt.mpr hi)) _).symm

theorem channel_attach (hv : 2 ≤ V) (hg : ChannelRelay β b k P G)
    {f : C(ChannelSpace V,ℝ)} (hf : channelShellSpace β b k 0 f) (w : ℝ) :
    channelForm (channelLaw β V) P f = channelForm (channelLaw β V) G f ∧
    ChannelRelay β b k (P+w • f) (G+w • f) ∧
    ChannelRelay β b k (w • f-P) (w • f-G) := by
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  have hi : Integrable (fun z => w * f z) (channelLaw β V) :=
    ribbon_int (continuous_const.mul f.continuous)
  refine ⟨hg.2 f (fun z u he => hf.1 z u fun i hi => he i (by omega)),
    ⟨⟨?_,?_⟩,?_⟩,⟨⟨?_,?_⟩,?_⟩⟩
  · intro z u he
    simp only [ContinuousMap.add_apply,ContinuousMap.smul_apply,hf.1 z u he,hg.1.1 z u he]
  · simp only [ContinuousMap.add_apply,ContinuousMap.smul_apply,smul_eq_mul]
    rw [integral_add (ribbon_int G.continuous) hi,integral_const_mul,hf.2,hg.1.2]; ring
  · intro g he
    rw [channel_add,channel_add,hg.2 g he]
  · intro z u he
    simp only [ContinuousMap.sub_apply,ContinuousMap.smul_apply,hf.1 z u he,hg.1.1 z u he]
  · simp only [ContinuousMap.sub_apply,ContinuousMap.smul_apply,smul_eq_mul]
    rw [integral_sub hi (ribbon_int G.continuous),integral_const_mul,hf.2,hg.1.2]; ring
  · intro g he
    rw [channel_sub,channel_sub,hg.2 g he]

#print axioms channel_relay
#print axioms channel_attach
end
end GapChain.Thermal
