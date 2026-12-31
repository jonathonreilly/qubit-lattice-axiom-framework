import WilsonPlanePowerLaw

/-! An explicit range of amplitudes where a gauge-invariant
patch observable suffices uniformly across all outer volumes.
No claim of optimality at the upper endpoint. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Filter

theorem subquarter (L : ℕ) [NeZero L] (h : 1 < L) (K : ℕ → ℕ) (g : ℕ → ℝ)
    (up : Tendsto K atTop atTop) {a : ℝ} (ap : 0 < a)
    (scaling : Tendsto (fun j => g j ^ 2 * (K j : ℝ) * Real.log (L:ℝ)) atTop (nhds a))
    (k : ℕ) (r : ℝ) (hr : r < 1/4) :
    localized L K (fun j => (g j ^ 2)⁻¹) (fun j => (K j:ℝ)^k * ((L:ℝ)^(K j))^r) := by
  obtain ⟨b,v⟩ := linear_beta L h K g up ap scaling
  apply amplified L K _ _ h up (v.mono fun _ t => t.1)
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds
    ((boost_limit L k r h hr b).comp up) ?_ ?_
  · exact Eventually.of_forall fun j => by positivity
  filter_upwards [v] with j y
  exact div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_right y.2 (show 0 ≤ (boost L (K j) k r)^4 by positivity))
    (by positivity)

#print axioms subquarter
end ObliqueWilson.Time.Tangent
