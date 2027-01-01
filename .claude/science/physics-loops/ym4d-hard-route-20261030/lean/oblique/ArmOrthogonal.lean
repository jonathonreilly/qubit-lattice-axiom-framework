import ArmWeightedNorm

/-! The reweighted successive differences telescope exactly
in the auxiliary quadratic form. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

theorem haar (f : Obs G N) : D.given ct 0 f = D.avg f := by
  ext U
  change (∫ V, weight 0 (D.join U V) * f (D.join U V) ∂base G N) /
    (∫ V, weight 0 (D.join U V) ∂base G N) = ∫ V, f (D.join U V) ∂base G N
  simp [weight]

theorem projection (f : Obs G N) :
    Q 0 (f - D.avg f) = Q 0 f - Q 0 (D.avg f) := by
  have h : bil 0 (D.avg f) f = Q 0 (D.avg f) := by
    rw [bil,pair_project ct 0 D _ (D.reads_avg f),haar]
    rfl
  rw [dual_difference,h,two_mul,add_sub_cancel_right]

theorem chain (f : Obs G N) (S : Finset (Site N)) (x : Site N) :
    auxiliary β (stage β D S f - stage β D (insert x S) f) =
      auxiliary β (stage β D S f) - auxiliary β (stage β D (insert x S) f) := by
  rw [auxiliary,auxiliary,auxiliary,mul_sub,reweighted,reweighted,← haar_step,projection,sub_div]

theorem auxiliary_nn (f : Obs G N) : 0 ≤ auxiliary β f :=
  div_nonneg (nonneg _ _) (integral_nonneg fun _ => (Real.exp_pos _).le)

#print axioms haar
#print axioms projection
#print axioms chain
#print axioms auxiliary_nn
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
