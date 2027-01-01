import Thermal.LogIntegral

namespace GapChain.Thermal
open MeasureTheory
noncomputable section

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [Nonempty X]
  [MeasurableSpace X] [OpensMeasurableSpace X]
  (μ : Measure X) [IsProbabilityMeasure μ] [μ.IsOpenPosMeasure]

/-- A direct mixed cost plus the product of the two costs incident
on the integrated variable. Costs are quarter oscillations. -/
theorem free_square (w u v z : C(X,ℝ)) {a b c : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hu : ∀ x y, u x - w x - (u y - w y) ≤ 4*a)
    (hv : ∀ x y, v x - w x - (v y - w y) ≤ 4*b)
    (hz : ∀ x, z x - u x - (v x - w x) ≤ 4*c) :
    freeLog μ z - freeLog μ u - (freeLog μ v - freeLog μ w) ≤ 4*(c+a*b) := by
  have h := free_cross μ w (u-w) (v-w) ha hb hu hv
  have he := free_mono μ z (w + (u-w) + (v-w)) (A := 4*c) (fun x => by
    simp only [ContinuousMap.add_apply,ContinuousMap.sub_apply]
    linarith only [hz x])
  rw [add_sub_cancel, add_sub_cancel w v] at h
  rw [add_sub_cancel] at he
  linarith only [h,he]

#print axioms free_square
end
end GapChain.Thermal
