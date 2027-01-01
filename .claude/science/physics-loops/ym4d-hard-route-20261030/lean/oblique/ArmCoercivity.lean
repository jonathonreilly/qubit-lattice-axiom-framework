import ArmSewn

/-! Coercivity of the conditional Haar variance for arbitrary
retained values. The lower bound counts the unaffected bases. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Raw
open ObliqueWilson.Local
variable (D : Region N)

theorem variance (hn : 2 ≤ N) {S : Finset (Face N)} (off : Free D S)
    (U : Field G N) (b : ℝ) :
    (S.card:ℝ) * β^2 ≤ 19200 *
      ∫ V, (β * action G (D.join U V) + b)^2 ∂base G N := by
  have k := Response.regression (0:ℝ) hn (fun _ => β) (difference β D U b) S (by
    intro p hp V T h
    rw [difference_value,difference_value,free_change D (off p hp) U V T h])
  let f := Response.source (N:=N) (fun _ => β) - difference β D U b
  have e (V : Field G N) : f V = β * action G (D.join U V) + b := by
    rw [show f V = Response.source (fun _ => β) V - difference β D U b V from rfl,
      apply_source,difference_value,← mul_sum,← action]
    ring
  change ∑ _ ∈ S, β ^2 ≤ penalty 0 * ∫ V, f V * f V ∂law G N 0 at k
  rw [sum_const,nsmul_eq_mul,law_int ct] at k
  simpa only [e,penalty,Response.scale,abs_zero,mul_zero,add_zero,one_pow,mul_one,
    weight,neg_zero,zero_mul,Real.exp_zero,one_mul,integral_const,probReal_univ,one_smul,
    div_one,sq] using k

#print axioms variance
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward
