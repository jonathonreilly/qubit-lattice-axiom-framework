import RadiusFixedInsertion

/-! Scalar Taylor error for three exponential differences. Use the linear approximation only after exact cancellation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

theorem prod_error {x y a b X Y A B : ℝ} (u : |x-a| ≤ X) (v : |y-b| ≤ Y)
    (l : |a| ≤ A) (r : |y| ≤ B) : |x*y - a*b| ≤ X*B + A*Y := by
  rw [show x*y - a*b = (x-a)*y + a*(y-b) by ring]
  apply (abs_add_le _ _).trans
  rw [abs_mul,abs_mul]
  exact add_le_add (mul_le_mul u r (abs_nonneg _) ((abs_nonneg _).trans u))
    (mul_le_mul l v (abs_nonneg _) ((abs_nonneg _).trans l))

variable (bp : 0 ≤ β) (b : β ≤ 1)
include bp
theorem scale_trace {x : ℝ} (h : |x| ≤ 1) : |β*x| ≤ β := by
  rw [abs_mul,abs_of_nonneg bp]
  exact mul_le_of_le_one_right bp h

include b
theorem single_loss {x : ℝ} (h : |x| ≤ 1) :
    |loss β x| ≤ 2*β ∧ |loss β x - β*x| ≤ β^2 := by
  have w : |-β*x| ≤ β := by rw [neg_mul,abs_neg]; exact scale_trace β bp h
  constructor
  · rw [loss,abs_sub_comm]
    exact (Real.abs_exp_sub_one_le (w.trans b)).trans (by linarith only [w])
  rw [loss,show 1 - Real.exp (-β*x) - β*x = -(Real.exp (-β*x)-1- -β*x) by ring,abs_neg]
  exact (Real.abs_exp_sub_one_sub_id_le (w.trans b)).trans (by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) w 2)

theorem triple_loss {x y z : ℝ} (h : |x| ≤ 1) (j : |y| ≤ 1) (k : |z| ≤ 1) :
    |loss β x * loss β y * loss β z - β^3 * (x*y*z)| ≤ 7 * β^4 := by
  have a := single_loss β bp b h
  have c := single_loss β bp b j
  have d := single_loss β bp b k
  have u := scale_trace β bp h
  have v := scale_trace β bp j
  have p := prod_error a.2 c.2 u c.1
  have t : |β*x*(β*y)| ≤ β*β := by
    rw [abs_mul]
    exact mul_le_mul u v (abs_nonneg _) bp
  rw [show β^3 * (x*y*z) = β*x*(β*y)*(β*z) by ring]
  exact (prod_error p d.2 t d.1).trans_eq (by ring)


#print axioms prod_error
#print axioms scale_trace
#print axioms single_loss
#print axioms triple_loss
end Seam
end ObliqueWilson.Time.Staple.Radius
