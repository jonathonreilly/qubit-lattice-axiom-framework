import RadiusWallError

/-! The corrected sum has a uniform error controlled by the distance from the two trace extremes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable (U : Field G N) (hn : 2 ≤ N) (bp : 0 ≤ β)

omit [NeZero N] in
theorem gauge_contrast (g : Site N → G.Carrier) :
    contrast (Fold.gauge g U) = contrast U := by
  have h (w : G.Carrier) : τ (g 0 * w * (g 0)⁻¹) = τ w := by
    exact (Response.cyc (g 0 * w) ((g 0)⁻¹)).trans (congrArg τ (inv_mul_cancel_left (g 0) w))
  simp only [contrast,splitAt,traceAt,Shear.based,h]

include hn bp in
theorem current_bound :
    |current β N U - 3/4 * contrast U| ≤ 1944 * β * defect U := by
  have r (j : Fin 3) :
      |both β j 1 N U + both β j 3 N U - contrast U / 4| ≤ 648 * β * defect U := by
    rw [contrast,abs_le]
    constructor <;> linarith only [abs_le.mp (both_control β U j 1 hn bp (Or.inl rfl)),
      abs_le.mp (both_control β U j 3 hn bp (Or.inr rfl))]
  simp only [current,ContinuousMap.add_apply,Fin.sum_univ_three,abs_le]
  constructor <;> linarith only [abs_le.mp (r 0),abs_le.mp (r 1),abs_le.mp (r 2)]

#print axioms gauge_contrast
#print axioms current_bound
end Surface
end ObliqueWilson.Time.Staple.Radius
