import ArmBath

/-! The heat-bath operator is a positive contraction in the
Wilson form. The square after an update is bounded by the
one-step autocorrelation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

theorem decreases (f : Obs G N) : bil β f (update β D f) ≤ Q β f := by
  have u : 0 ≤ ∑ x, Q β (f - atSite β D x f) := sum_nonneg fun _ _ => nonneg β _
  rw [dirichlet,map_sub] at u
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right u count_pos)

theorem jensen (f : Obs G N) : Q β (update β D f) ≤ bil β f (update β D f) := by
  let g := update β D f
  have a := sum_le_sum (s:=univ) (fun x _ => Columns.two β g (atSite β D x f))
  rw [← mul_sum,← total,sum_add_distrib,sum_const,card_univ,nsmul_eq_mul,← diagonal] at a
  change 2*(count N * Q β g) ≤ count N * Q β g + count N * bil β f g at a
  apply le_of_mul_le_mul_left _ (count_pos (N:=N))
  change count N * Q β g ≤ count N * bil β f g
  linarith only [a]

theorem contract (f : Obs G N) : Q β (update β D f) ≤ Q β f :=
  (jensen β D f).trans (decreases β D f)

def run (m : ℕ) := update β D ^ m

theorem step (m : ℕ) (f : Obs G N) :
    run β D (m+1) f = update β D (run β D m f) := by
  rw [run,pow_succ',Module.End.mul_apply]
  rfl

theorem anti (f : Obs G N) : Antitone (fun j => Q β (run β D j f)) := by
  refine antitone_nat_of_succ_le fun j => ?_
  rw [step]
  exact contract β D _

theorem cross (f : Obs G N) (i j : ℕ) :
    bil β (run β D i f) (run β D j f) = bil β f (run β D (i+j) f) := by
  induction i generalizing j with
  | zero => rw [Nat.zero_add,run,pow_zero,Module.End.one_apply]
  | succ i ih => rw [step,← adjoint,← step,ih,show i+1+j=i+(j+1) by omega]

#print axioms decreases
#print axioms jensen
#print axioms contract
#print axioms anti
#print axioms cross
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
