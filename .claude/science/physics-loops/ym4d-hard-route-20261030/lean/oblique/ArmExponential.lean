import ArmSewn

/-! Compare fluctuations of a log density to the two
oppositely tilted weights. -/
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

open Real

theorem half (x : ℝ) (h : 0 ≤ x) : x ≤ 2 * (exp (x/2) - exp (-(x/2))) := by
  have a : exp (-(x/2)) ≤ 1 := exp_le_one_iff.mpr (by linarith)
  linarith only [a,add_one_le_exp (x/2)]

theorem two_sided (x : ℝ) : x^2 ≤ 4 * (exp x + exp (-x) - 2) := by
  have t : 2 * (exp (x/2) - exp (-(x/2))) ^ 2 =
      2 * (exp x + exp (-x) - 2) := by
    have a : exp (x/2) ^ 2 = exp x := by rw [sq,← exp_add]; ring_nf
    have b : exp (-(x/2)) ^ 2 = exp (-x) := by rw [sq,← exp_add]; ring_nf
    have c : exp (x/2) * exp (-(x/2)) = 1 := by rw [← exp_add,add_neg_cancel,exp_zero]
    linarith only [a,b,c]
  rcases le_total 0 x with h|h
  · linarith only [t,pow_le_pow_left₀ h (half x h) 2]
  have u := half (-x) (neg_nonneg.mpr h)
  rw [neg_div,neg_neg] at u
  linarith only [t,pow_le_pow_left₀ (neg_nonneg.mpr h) u 2]

theorem log_bound (U V : Field G N) :
    (β * action G (D.join U V) + log (D.density ct β U))^2 ≤
      4 * ((D.density ct β U) * weight (-β) (D.join U V) +
        weight β (D.join U V) / D.density ct β U - 2) := by
  have p := D.pos ct β U
  refine (two_sided _).trans_eq ?_
  rw [neg_add,exp_add,exp_add,exp_log p,exp_neg (log _),exp_log p,weight,weight,neg_neg,
    neg_mul,div_eq_mul_inv]
  ring

#print axioms two_sided
#print axioms log_bound
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward
