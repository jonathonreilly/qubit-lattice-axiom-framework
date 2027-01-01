import Thermal.ChannelMotion

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {D : Fin V → Prop} [DecidablePred D] {c : ℝ}

def ChannelPairRatio (D : Fin V → Prop) [DecidablePred D] (β c : ℝ)
    (z u : ChannelSpace V) :=
  ∀ y w : ChannelSpace V,
    let W := channelWeight β V
    let F := channelFill (n := fun _ => V) D
    c * (W (F z w) * W (F u y)) ≤ W (F z y) * W (F u w)

theorem channel_pdf_le {z u : ChannelSpace V} (h : ChannelPairRatio D β c z u)
    (y : ChannelSpace V) : c * channelPdf D β u y ≤ channelPdf D β z y := by
  let W := channelWeight β V
  let M := channelIntegral D β 1
  let F := channelFill (n := fun _ => V) D
  have hm (x) : channelIntegral D β 1 x = (∫ t, W (F x t) ∂channelHaar V) := by
    simp only [channelIntegral,ContinuousMap.one_apply,mul_one,W,F]
  have hi (x) : Integrable (fun t => W (F x t)) (channelHaar V) := by
    simpa only [ContinuousMap.one_apply,mul_one] using channel_weight_int D β x 1
  change c * (W (F u y) / M u) ≤ W (F z y) / M z
  rw [← mul_div_assoc,div_le_div_iff₀ (channel_mass_pos D β u) (channel_mass_pos D β z),
    hm,hm,← integral_const_mul,← integral_const_mul]
  refine integral_mono ((hi z).const_mul _) ((hi u).const_mul _) ?_
  intro w
  dsimp only
  rw [mul_right_comm c,mul_assoc]
  exact h y w

theorem channel_score_size {z u : ChannelSpace V} (h : ChannelPairRatio D β c z u) :
    let S := channelScore D β z u
    c * channelForm (channelHaar V) S S ≤ 1-c := by
  let S := channelScore D β z u
  let P := channelPdf D β u
  let Q := channelPdf D β z
  let R := ((1-2*c) • P + c • Q)
  let μ := channelHaar V
  have hl : c * channelForm μ S S ≤ channelForm μ R 1 := by
    rw [channelForm,← integral_const_mul]
    refine integral_mono ((channel_integrable μ S S).const_mul c) (channel_integrable μ R 1) ?_
    intro y
    change c * (S y * S y) ≤ R y * 1
    simp only [S,channelScore,ContinuousMap.coe_mk,← sq,div_pow,Real.sq_sqrt (channel_pdf_pos D β z y).le,
      R,ContinuousMap.add_apply,ContinuousMap.smul_apply,smul_eq_mul,mul_one]
    rw [← mul_div_assoc,div_le_iff₀ (channel_pdf_pos D β z y)]
    unfold P Q
    linarith only [mul_le_mul_of_nonneg_right (channel_pdf_le h y) (channel_pdf_pos D β u y).le]
  unfold R P Q at hl
  rw [channel_add,channel_smul,channel_smul,channel_pdf_one,channel_pdf_one] at hl
  exact hl.trans_eq (by ring)

#print axioms channel_pdf_le
#print axioms channel_score_size
end
end GapChain.Thermal
