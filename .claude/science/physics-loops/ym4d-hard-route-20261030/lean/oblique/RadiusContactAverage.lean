import RadiusContactSpatial

/-! Average the displaced bound with independent probability weights on the two time slices. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Contact
open Columns Smear

variable (c : Site N → ℝ) (p : ∀ x, 0 ≤ c x) (u : ∑ x, c x = 1)
include p u

theorem convex_sum (f : Site N → ℝ) (K : ℝ) (h : ∀ x, c x ≠ 0 → |f x| ≤ K) :
    |∑ x, c x * f x| ≤ K := by
  apply (abs_sum_le_sum_abs _ _).trans
  calc
    _ ≤ ∑ x, c x * K := by
      refine sum_le_sum fun x _ => ?_
      by_cases k : c x = 0
      · simp [k]
      rw [abs_mul,abs_of_nonneg (p x)]
      exact mul_le_mul_of_nonneg_left (h _ k) (p x)
    _ = K := by rw [← sum_mul,u,one_mul]

theorem small_mean (hc : Ward.spatial c) (small : |β| ≤ 1/64000) {t : ℕ} (ok : 2*t ≤ N) :
    |V β (Columns.expand c (clover N)) t| ≤ 64000 / 2^t := by
  have e (x : Site N) (g : Obs G N) :
      bil β (c x • tr x (clover N)) g = c x * bil β (tr x (clover N)) g := by
    rw [Columns.sym,map_smul,smul_eq_mul,Columns.sym]
  rw [V,Columns.cross,abs_neg,Columns.expand,bil_sum]
  simp only [e,map_sum,map_smul,smul_eq_mul]
  refine convex_sum c p u _ _ fun x a => convex_sum c p u _ _ fun y b => ?_
  exact between β small ok (hc x a) (hc y b)

omit p u in
theorem weight_nn {t : ℕ} (a : 0 < t) (x : Site N) : 0 ≤ Smear.spatial N t x := by
  apply prod_nonneg
  intro i _
  unfold Smear.line
  split_ifs
  · exact zero_le_one
  · exact le_rfl
  exact (w_pos a _).le

#print axioms convex_sum
#print axioms small_mean
#print axioms weight_nn
end Contact
end ObliqueWilson.Time.Staple.Radius
