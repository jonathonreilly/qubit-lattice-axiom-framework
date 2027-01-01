import ArmBathSum

/-! The cost of the decomposition controls the decay of the
heat-bath iterates. This bound need not be uniform in volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

def energy (v : Site N → Obs G N) := count N * ∑ x, Q β (v x)
variable {v : Site N → Obs G N} (c : Centered β D v)

include c
theorem gradient (u : Obs G N) (x : Site N) :
    2 * count N * bil β u (v x) ≤ Q β (u-atSite β D x u) + count N^2 * Q β (v x) := by
  let w := atSite β D x u
  have e : bil β w (v x) = 0 := by
    rw [bil,pair_project ct β (keep D {x}) w (project_kept _ _ ct β u),c x,map_zero]
  have b := Columns.two β (u-w) (count N • v x)
  rw [map_smul,smul_eq_mul,scaleQ,Columns.sym β (u-w),map_sub,
    Columns.sym β (v x) w,e,sub_zero,Columns.sym β (v x) u] at b
  rw [mul_assoc]
  exact b

theorem pairing (u : Obs G N) :
    2 * bil β u (∑ x, v x) ≤ bil β u (u - update β D u) + energy β v := by
  have a := sum_le_sum (s:=univ) (fun x _ => gradient β D c u x)
  rw [← mul_sum,sum_add_distrib,← mul_sum,dirichlet] at a
  rw [map_sum,energy]
  apply le_of_mul_le_mul_left _ (count_pos (N:=N))
  linarith only [a]

theorem descent (m : ℕ) :
    m * Q β (run β D m (∑ x, v x)) ≤ energy β v := by
  let f := ∑ x, v x
  have a := pairing β D c (partialSum β D f m)
  rw [telescope,map_sub] at a
  change 2 * bil β (partialSum β D f m) f ≤ _ at a
  exact (accumulated β D f m).trans (by linarith only [a,nonnegative β D f m])

#print axioms gradient
#print axioms pairing
#print axioms descent
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
