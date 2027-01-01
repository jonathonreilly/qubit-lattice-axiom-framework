import ArmBathTest

/-! Measure intermediate differences with the square of the
density. Use the partition function only once. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

def auxiliary (f : Obs G N) :=
  Q 0 (mass β N * f) / (∫ U : Field G N, weight β U ∂base G N)

def ratio (β : ℝ) (N : ℕ) [NeZero N] := ‖mass β N‖ * ‖mass (-β) N‖

theorem reciprocal (U : Field G N) : mass β N U * mass (-β) N U = 1 := by
  change weight β U * weight (-β) U = _
  rw [weight,weight,← Real.exp_add,neg_neg,neg_mul,neg_add_cancel,Real.exp_zero]

theorem ratio_ge : 1 ≤ ratio β N := by
  have a (b : ℝ) : mass b N 1 ≤ ‖mass b N‖ :=
    (le_abs_self _).trans (by simpa only [Real.norm_eq_abs] using (mass b N).norm_coe_le_norm 1)
  rw [← reciprocal β (1 : Field G N)]
  exact mul_le_mul (a β) (a (-β)) (mass_pos _ _).le (norm_nonneg _)

theorem compare (f : Obs G N) :
    Q β f ≤ ‖mass (-β) N‖ * auxiliary β f ∧
    ‖mass (-β) N‖ * auxiliary β f ≤ ratio β N * Q β f := by
  let Z := ∫ U : Field G N, weight β U ∂base G N
  have z : 0 ≤ Z := integral_nonneg fun _ => (Real.exp_pos _).le
  have e : Q β f = (∫ U, weight β U * (f U * f U) ∂base G N) / Z := law_int ct β _
  let g := mass β N * f
  have u : Q 0 g = ∫ U, g U * g U ∂base G N := by
    change (∫ U, g U * g U ∂law G N 0) = _
    simp [law_int ct,weight]
  have i : Integrable (fun U => weight β U * (f U * f U)) (base G N) :=
    mul_int _ (mass β N) (f*f)
  have h (b : ℝ) (U : Field G N) : mass b N U ≤ ‖mass b N‖ :=
    (le_abs_self _).trans (by simpa only [Real.norm_eq_abs] using (mass b N).norm_coe_le_norm U)
  rw [e,auxiliary,u,← mul_div_assoc,← mul_div_assoc,← integral_const_mul,← integral_const_mul]
  constructor
  · apply div_le_div_of_nonneg_right _ z
    apply integral_mono i ((mul_int _ g g).const_mul _)
    intro U
    change mass β N U * (f U * f U) ≤ _ * (mass β N U * f U * (mass β N U * f U))
    refine le_trans ?_ (mul_le_mul_of_nonneg_right (h (-β) U) (mul_self_nonneg _))
    have w := reciprocal β U
    linarith only [congrArg (fun x => x * (mass β N U * (f U * f U))) w]
  apply div_le_div_of_nonneg_right _ z
  apply integral_mono ((mul_int _ g g).const_mul _) (i.const_mul _)
  intro U
  change _ * (mass β N U * f U * (mass β N U * f U)) ≤ ratio β N * (mass β N U * (f U * f U))
  unfold ratio
  linarith only [mul_le_mul_of_nonneg_right (h β U)
    (mul_nonneg (norm_nonneg (mass (-β) N)) (mul_nonneg (mass_pos β U).le (mul_self_nonneg (f U))))]

#print axioms reciprocal
#print axioms ratio_ge
#print axioms compare
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
