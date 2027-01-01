import RadiusTailBox

/-! The squared norm of the sum of all site residuals is bounded by a universal multiple of the squared coefficients in local Wilson units. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

variable {B : ℕ} (per : N = 2*B) (bp : 0 ≤ β) (c : Site N → ℝ)
include per bp

theorem one_cost (i x : Site N) :
    (max 1 β)^2 * Q β (c x • diff β i (tr x (clover N))) ≤ 4147200 * c x^2 := by
  have a : (max 1 β)^2 * Q β (clover N) ≤ 4147200 := by
    rcases le_total 1 β with h|h
    · rw [max_eq_right h]
      exact coupling_bound β per bp
    rw [max_eq_left h,one_pow,one_mul]
    linarith only [Shear.moment β N]
  have b : Q β (diff β i (tr x (clover N))) ≤ Q β (tr x (clover N)) :=
    Wave.min_square (law G N β) _ _ (own β i _)
  rw [show Q β (tr x (clover N)) = Q β (clover N) from invariant β _ _ _] at b
  rw [scaleQ]
  linarith only [mul_le_mul_of_nonneg_left b (show 0 ≤ (max 1 β)^2 * c x^2 by positivity),
    mul_le_mul_of_nonneg_left a (sq_nonneg (c x))]

theorem site_cost (i : Site N) :
    (max 1 β)^2 * Q β (diff β i (Columns.expand c (clover N))) ≤
      (81 * 4147200) * ∑ v ∈ box N, c (i-v)^2 := by
  rw [box_sum]
  apply (mul_le_mul_of_nonneg_left (box_estimate β _) (sq_nonneg _)).trans
  have t := sum_le_sum (s:=box N) fun v _ => one_cost β per bp c i (i-v)
  rw [← mul_sum,← mul_sum] at t
  linarith only [t]

def totalCost : ℝ := 6586 * 81 * 81 * 4147200

theorem sum_cost :
    (max 1 β)^2 * Q β (∑ i, diff β i (Columns.expand c (clover N))) ≤ totalCost * norm2 c := by
  let R (i : Site N) := diff β i (Columns.expand c (clover N))
  have w := (total_count β R (nearSet N) (fun _ _ e => orthogonal β e c)).trans
    (mul_le_mul_of_nonneg_right
      (show ((nearSet N).card:ℝ) ≤ 6586 by exact_mod_cast radius_count (N:=N))
      (sum_nonneg fun i _ => nonneg β (R i)))
  have t := sum_le_sum (s:=univ) fun i _ => site_cost β per bp c i
  rw [← mul_sum,← mul_sum] at t
  apply (mul_le_mul_of_nonneg_left w (sq_nonneg _)).trans
  unfold totalCost R
  linarith only [t,box_all c]

#print axioms one_cost
#print axioms site_cost
#print axioms sum_cost
end Pin
end ObliqueWilson.Time.Staple.Radius
