import Thermal.ChannelForm
import Thermal.RibbonCancel

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
variable {X : Type} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [BorelSpace X]

theorem channel_square_bound (μ : Measure X) [IsProbabilityMeasure μ]
    (f : C(X,ℝ)) {K : ℝ} (hf : ∀ z, ‖f z‖ ≤ K) :
    channelForm μ f f ≤ K^2 := by
  have hp (z) : f z * f z ≤ K^2 := by
    rw [← sq,← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) (hf z) _
  simpa only [channelForm,integral_const,probReal_univ,one_smul] using
    (integral_mono (channel_integrable μ f f) (integrable_const (K^2)) hp)

def channelCenter (μ : Measure X) (f : C(X,ℝ)) : C(X,ℝ) :=
  f - (∫ z, f z ∂μ) • (1 : C(X,ℝ))

theorem channel_centered (μ : Measure X) [IsProbabilityMeasure μ] (f g : C(X,ℝ)) :
    (∫ z, channelCenter μ f z ∂μ) = 0 ∧
    channelForm μ (channelCenter μ f) g =
      (∫ z, f z * g z ∂μ) - (∫ z, f z ∂μ) * ∫ z, g z ∂μ ∧
    channelForm μ (channelCenter μ f) (channelCenter μ f) ≤ channelForm μ f f := by
  have he : channelForm μ 1 f = ∫ z, f z ∂μ := by simp [channelForm]
  have ht : channelForm μ 1 1 = 1 := by simp [channelForm]
  refine ⟨?_,?_,?_⟩
  · simp only [channelCenter,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
      smul_eq_mul,ContinuousMap.one_apply,mul_one]
    rw [integral_sub (ribbon_int f.continuous) (integrable_const _)]
    simp
  · rw [channelCenter,channel_sub,channel_smul]
    simp [channelForm]
  · unfold channelCenter
    rw [channel_sub,channel_comm μ f,channel_smul,channel_comm μ 1,channel_sub,
      channel_smul,channel_sub,channel_smul,channel_comm μ f 1,he,ht]
    nlinarith [sq_nonneg (∫ z, f z ∂μ)]

#print axioms channel_square_bound
#print axioms channel_centered
end
end GapChain.Thermal
