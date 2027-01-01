import WilsonShearTorus
import WilsonPlaneSpatialShift
import WilsonPlaneAngleBound

/-! A squared path ratio can be localized on the near wall.
The conditional mean of the square need not be the square of
the conditional mean. Use the latter only as a trial function. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

theorem best (A : Region N) (f g : Obs G N) (h : A.reads g) :
    Q β (f - A.given ct β f) ≤ Q β (f - g) := by
  let v := A.given ct β f
  have r : A.reads (v - g) := by
    intro U V
    simp only [ContinuousMap.sub_apply, v, Region.given, project_kept _ _ _ _ f U V, h U V]
  have w : bil β (v-g) (f-v) = 0 := by
    rw [map_sub]
    exact sub_eq_zero.mpr (pair_project ct β A _ r f)
  have k := nonneg β (v-g)
  change Q β (f-v) ≤ _
  rw [show f-g = (f-v)+(v-g) by abel,Q,Q,map_add,Columns.sym β ((f-v)+(v-g)) (f-v),
    Columns.sym β _ (v-g),map_add,map_add,Columns.sym β (f-v) (v-g),w]
  unfold Q at k
  linarith only [k]

theorem squared (A : Region N) (f : Obs G N) (h : ∀ U, |f U| ≤ 2) :
    Q β (f*f - A.given ct β (f*f)) ≤ 16 * Q β (f - A.given ct β f) := by
  let v := A.given ct β f
  have r : A.reads v := project_kept _ _ _ _ _
  have b (U) : |(f+v) U| ≤ 4 :=
    (abs_add_le _ _).trans (by linarith only [h U,show |v U| ≤ 2 from given_abs ct β A f h U])
  refine (best β A (f*f) (v*v) (Strip.product r r)).trans ?_
  rw [show f*f-v*v = (f-v)*(f+v) by ring]
  have a := Junction.multiply ct β (f-v) (f+v) b
  rw [show (4:ℝ)^2 = 16 by norm_num] at a
  exact a

#print axioms best
#print axioms squared
end Arm
end ObliqueWilson.Time.Shear.Ward
