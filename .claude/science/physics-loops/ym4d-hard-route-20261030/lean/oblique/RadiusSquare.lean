import RadiusClip

/-! Remove the denominator at arbitrary truncation threshold
and moment order. The error grows linearly in the number of
sites and can be made smaller than any fixed inverse power
of the threshold. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

variable {R : ℝ} (k : ℕ) (rp : 0 < R) (A : Region N)
variable (hn : 2 ≤ N) {v : Obs G N} (bd : ∀ U, |v U| ≤ 1)
include rp hn bd

theorem single :
    Q β (responseAt β p i A v) ≤
      (1+R) * charge β p i A v + 4/R^k * momentLimit (k+1) := by
  let g := responseAt β p i A v
  let y := damped β p i A v
  let h := y*g
  have m : A.reads g := project_kept _ _ ct β _
  have d : A.reads y := Spatial.reads _ _ _ _ _
  have r : A.reads h := by
    intro U V
    simp only [h,ContinuousMap.mul_apply,m U V,d U V]
  have eq : Q β g = charge β p i A v + bil β h (densityAt β p i A) := by
    have a := congrArg (bil β g) (multiply β p i A v)
    change Q β g = bil β g (y+densityAt β p i A*y) at a
    rw [a,map_add,Columns.sym β g y,product]
    rfl
  rw [show responseAt β p i A v = g from rfl,eq,parts β p i A _ r]
  have u := Spatial.penalty β p i k hn h
    (fun U => (Spatial.limits β p i A bd U).1) (fun U => (Spatial.limits β p i A bd U).2) rp
  have e : (∫ U, h U ∂law G N β) = charge β p i A v := by
    change (∫ U, y U * g U ∂law G N β) = ∫ U, g U * y U ∂law G N β
    simp only [mul_comm]
  rw [e] at u
  linarith only [u]

theorem Schedule.unweighted {j : ℕ} (s : Schedule N j) :
    s.energy β v ≤ 4*(1+R) * Sweep.innovation β j v +
      s.D.card * (4/R^k * momentLimit (k+1)) := by
  have h := sum_le_sum (s:=s.D) fun p _ => single β p (s.move p) k rp (s.A p) hn bd
  rw [sum_add_distrib,← mul_sum,sum_const,nsmul_eq_mul] at h
  change s.energy β v ≤ (1+R)*s.weighted β v + _ at h
  refine h.trans (add_le_add ?_ le_rfl)
  linarith only [mul_le_mul_of_nonneg_left (s.exposure β v hn) (by positivity : 0 ≤ 1+R)]

#print axioms single
#print axioms Schedule.unweighted
end Spatial
end ObliqueWilson.Time.Staple.Radius
