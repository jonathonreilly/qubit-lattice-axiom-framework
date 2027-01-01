import RadiusWallDegree

/-! Strict positivity of the corrected two-sided form, uniform on compact intervals of positive coupling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open TraceApprox

theorem extract_price {q z a c d t y : ℝ}
    (qp : 0 < q) (zp : 0 < z) (ap : 0 < a) (dp : 0 < d)
    (e : a ≤ c) (h : q*z ≤ t)
    (b : c*t^2 ≤ d*z*(y*z)) :
    a*q^2/d ≤ y := by
  have k := mul_le_mul e (pow_le_pow_left₀ (mul_pos qp zp).le h 2)
    (sq_nonneg _) (ap.trans_le e).le
  rw [div_le_iff₀ dp]
  apply le_of_mul_le_mul_right _ (pow_pos zp 2)
  linarith only [k.trans b]

variable {l K : ℝ} (lp : 0 < l) (kp : 0 ≤ K)

include lp kp
theorem positive_cost :
    ∃ c : ℝ, 0 < c ∧ ∀ {N : ℕ} [NeZero N] {B : ℕ} {β : ℝ}, N = 2*B → 4 ≤ B →
      l ≤ β → β ≤ K → c ≤ firstCost β N := by
  obtain ⟨q,p,k,h⟩ := uniform_signal kp
  let n := 4*(2*k+1)
  have a : 0 < coeff l n := by rw [TraceApprox.coeff]; positivity
  have d : 0 < factor K * fee ^ (2*k+1) := mul_pos (Real.exp_pos _) (pow_pos fee_pos _)
  refine ⟨coeff l n * q^2 / (factor K * fee^(2*k+1)),by positivity,?_⟩
  intro N nz B β per size bl bk
  have bp := lp.le.trans bl
  have r : coeff l n ≤ coeff β n :=
    div_le_div_of_nonneg_right (pow_le_pow_left₀ lp.le bl _) (by positivity)
  have w := price_bound β per size bp bk k
  rw [mul_right_comm (factor K)] at w
  exact extract_price p (Information.Z_pos G ct N β) a d r (h per size bp bk) w

#print axioms extract_price
#print axioms positive_cost
end Surface
end ObliqueWilson.Time.Staple.Radius
