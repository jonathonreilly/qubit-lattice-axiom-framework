import ArmCorrection

/-! The random-scan heat bath keeps D fixed. At a site the links
out of that site and its transverse image are integrated with
the Wilson conditional law. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

def count (N : ℕ) [NeZero N] : ℝ := Fintype.card (Site N)

theorem count_pos : 0 < count N := by
  unfold count
  exact_mod_cast (Fintype.card_pos (α:=Site N))

def atSite (x : Site N) : Module.End ℝ (Obs G N) := (keep D {x}).given ct β

def update : Module.End ℝ (Obs G N) := (count N)⁻¹ • ∑ x, atSite β D x

theorem total (f g : Obs G N) :
    count N * bil β f (update β D g) = ∑ x, bil β f (atSite β D x g) := by
  rw [update,LinearMap.smul_apply,LinearMap.sum_apply,map_smul,map_sum,smul_eq_mul,
    mul_inv_cancel_left₀ count_pos.ne']

theorem pair (x : Site N) (f g : Obs G N) :
    bil β f (atSite β D x g) = bil β (atSite β D x f) (atSite β D x g) := by
  rw [Columns.sym β f,Columns.sym β (atSite β D x f)]
  exact pair_project ct β (keep D {x}) _ (project_kept _ _ ct β g) f

theorem adjoint (f g : Obs G N) :
    bil β f (update β D g) = bil β (update β D f) g := by
  apply mul_left_cancel₀ (count_pos (N:=N)).ne'
  rw [Columns.sym β (update β D f),total,total]
  exact sum_congr rfl fun x _ => by rw [pair,pair β D x g,Columns.sym]

theorem diagonal (f : Obs G N) :
    count N * bil β f (update β D f) = ∑ x, Q β (atSite β D x f) := by
  rw [total]
  exact sum_congr rfl fun x _ => pair β D x f f

theorem dirichlet (f : Obs G N) :
    ∑ x, Q β (f - atSite β D x f) = count N * bil β f (f - update β D f) := by
  have a (x : Site N) : Q β (f - atSite β D x f) = Q β f - Q β (atSite β D x f) := by
    rw [dual_difference,Columns.sym β _ f,pair β D x f f]
    unfold Q
    ring
  simp_rw [a]
  rw [sum_sub_distrib,sum_const,card_univ,nsmul_eq_mul,← diagonal,map_sub,mul_sub]
  rfl

#print axioms total
#print axioms pair
#print axioms adjoint
#print axioms diagonal
#print axioms dirichlet
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
