import Thermal.ChannelScoreSize

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {D : Fin V → Prop} [DecidablePred D] {c : ℝ}

theorem channel_single {z u : ChannelSpace V} (hc : 0 ≤ c)
    (h : ChannelPairRatio D β c z u) :
    ChannelFamily D β z (fun _ : Fin 1 => u) (fun _ => Real.sqrt c) := by
  let S := channelScore D β z u
  let μ := channelHaar V
  have hh : c * channelForm μ S S ≤ 1 :=
    (channel_score_size h).trans (sub_le_self _ hc)
  intro a
  dsimp only
  rw [Fin.sum_univ_one,Fin.sum_univ_one,smul_smul,channel_smul,
    channel_comm,channel_smul,← mul_assoc,← sq,mul_pow,Real.sq_sqrt hc,mul_assoc]
  exact mul_le_of_le_one_right (sq_nonneg _) hh

theorem channel_single_bound {z u : ChannelSpace V} (hc : 0 ≤ c)
    (h : ChannelPairRatio D β c z u) {g H : C(ChannelSpace V,ℝ)}
    (hh : ChannelMajorant D β g H) : c*(g u - g z)^2 ≤ H z := by
  have hi := hh z _ _ _ (channel_single hc h)
  rw [Fin.sum_univ_one,mul_pow,Real.sq_sqrt hc] at hi
  exact hi

theorem channel_spread (hv : 2 ≤ V)
    {g H : C(ChannelSpace V,ℝ)} (hg : (∫ z, g z ∂channelLaw β V) = 0)
    (h : ∀ z u, c*(g u - g z)^2 ≤ H z) :
    2*c*channelForm (channelLaw β V) g g ≤ ∫ z, H z ∂channelLaw β V := by
  let μ := channelLaw β V
  have : IsProbabilityMeasure μ := jointState_probability _ _ _ _ hv
  let v := channelForm μ g g
  have hz (z) : c*(v + g z*g z) ≤ H z := by
    have hl : (∫ u, c*channelOffset g (g z) u ∂μ) ≤ ∫ _ : ChannelSpace V, H z ∂μ := by
      refine integral_mono ((ribbon_int (channelOffset g (g z)).continuous).const_mul c)
        (integrable_const _) ?_
      intro u
      have ht := h z u
      simp only [channelOffset,ContinuousMap.coe_mk]
      linarith only [ht]
    rw [integral_const_mul,channel_offset hv _ _ _ hg,integral_const,probReal_univ,one_smul,sq] at hl
    exact hl
  have hi : Integrable (fun z => v + g z*g z) μ := (integrable_const _).add (channel_integrable μ g g)
  have hl := integral_mono (hi.const_mul c) (ribbon_int H.continuous) hz
  rw [integral_const_mul,integral_add (integrable_const _) (channel_integrable μ g g),
    integral_const,probReal_univ,one_smul] at hl
  change c*(v+v) ≤ _ at hl
  exact le_trans (le_of_eq (show 2*c*v = c*(v+v) by ring)) hl

#print axioms channel_single
#print axioms channel_single_bound
#print axioms channel_spread
end
end GapChain.Thermal
