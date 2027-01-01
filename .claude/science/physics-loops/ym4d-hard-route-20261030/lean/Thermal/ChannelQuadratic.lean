import Thermal.ChannelForm

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
variable {X : Type} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsFiniteMeasure μ]
  {q : ℝ} {P G U : C(X,ℝ)}
set_option maxHeartbeats 600000

theorem channel_residual (μ : Measure X) [IsFiniteMeasure μ] (U f : C(X,ℝ)) (c w : ℝ) :
    0 ≤ c^2 * channelForm μ U U - 2*c*w*channelForm μ U f + w^2 * channelForm μ f f := by
  have h := channel_pos μ (w • f - c • U)
  rw [channel_minus,channel_smul μ U f,channel_smul μ U,channel_comm μ U,channel_smul] at h
  linarith only [h]

theorem channel_forward (hq : 0 < q) (hl : q ≤ 1)
    (hc : channelForm μ U U ≤ q^2 * channelForm μ G G)
    {f : C(X,ℝ)} (he : channelForm μ P f = channelForm μ U f) (w : ℝ) :
    (1-q) * (channelForm μ (P+w • f) (P+w • f) +
      q * channelForm μ (U+w • f) (U+w • f)) ≤
    (1-q) * (channelForm μ P P + q * channelForm μ G G) + (1+q)*w^2*channelForm μ f f := by
  rw [channel_plus,channel_plus,he]
  apply le_of_mul_le_mul_left _ hq
  linarith only [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hc),
    mul_nonneg (show 0 ≤ 1+q by positivity) (channel_residual μ U f (1-q) (q*w))]

theorem channel_backward (hq : 0 < q) (hl : q ≤ 1)
    (hc : channelForm μ U U ≤ q^2 * channelForm μ G G)
    {f : C(X,ℝ)} (he : channelForm μ P f = channelForm μ U f) (w : ℝ) :
    (1+q) * (channelForm μ P P - q * channelForm μ G G) + (1-q)*w^2*channelForm μ f f ≤
    (1+q) * (channelForm μ (w • f-P) (w • f-P) -
      q * channelForm μ (w • f-U) (w • f-U)) := by
  rw [channel_minus,channel_minus,he]
  apply le_of_mul_le_mul_left _ hq
  linarith only [mul_nonneg (show 0 ≤ 1+q by positivity) (sub_nonneg.mpr hc),
    mul_nonneg (sub_nonneg.mpr hl) (channel_residual μ U f (1+q) (q*w))]

#print axioms channel_residual
#print axioms channel_forward
#print axioms channel_backward
end
end GapChain.Thermal
