import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

variable {B R Q H s t δ : ℝ}

theorem square_dilation (u a w : ℝ) (hw : 0 ≤ w) (ht : t^2 ≤ 2) :
    (t^2*u-a)^2 + 2*t^2*w ≤ 8*((u-a)^2 + 2*w) + 2*((t^2-1)*a)^2 := by
  have hc := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (sq_nonneg _) ht 2) (sq_nonneg (u-a))
  linarith only [hc,mul_le_mul_of_nonneg_right ht hw,hw,
    sq_nonneg (t^2*(u-a) - (t^2-1)*a)]

/-- The universal lower bound on R times the loss controls
the error of normalizing the first difference to B. -/
theorem normalization_error (hb : 0 < B) (hr : R = Q+2)
    (hs : s*(B+2) = 1) (hn : 0 ≤ H) (hc : 2*(1-s*R)^2 ≤ R*H)
    (ht : t^2 * Q = B) (ht' : t^2 ≤ 2) :
    2*((t^2-1)*(1-2*s))^2 ≤ (2*B+8)*H := by
  have he : (t^2-1)*(1-2*s) = t^2*(1-s*R) := by
    rw [hr]
    linarith only [hs,congrArg (fun a : ℝ => s*a) ht]
  have hl : (t^2)^2 * R ≤ 2*B+8 := by
    rw [hr]
    linarith only [congrArg (fun a : ℝ => t^2*a) ht,mul_le_mul_of_nonneg_right ht' hb.le,
      pow_le_pow_left₀ (sq_nonneg _) ht' 2]
  rw [he,mul_pow]
  linarith only [mul_le_mul_of_nonneg_left hc (sq_nonneg (t^2)),
    mul_le_mul_of_nonneg_right hl hn]

theorem small_cost (hb : 0 < B) (hq : Q ≤ B/2) (hr : R = Q+2)
    (hs : s*(B+2) = 1) (hs₀ : 0 < s) (hn : 0 ≤ H)
    (hc : 2*(1-s*R)^2 ≤ R*H) : s*(1-2*s)^2/2 ≤ H := by
  have hl : 0 ≤ 1-2*s := by linarith only [hs,mul_pos hb hs₀]
  have ha : (1-2*s)/2 ≤ 1-s*R := by
    rw [hr]
    linarith only [hs,mul_le_mul_of_nonneg_left hq hs₀.le]
  have hk : s*R ≤ 1 := by linarith only [ha,hl]
  have he := pow_le_pow_left₀ (div_nonneg hl (by norm_num)) ha 2
  linarith only [mul_le_mul_of_nonneg_left he hs₀.le,mul_le_mul_of_nonneg_left hc hs₀.le,
    mul_le_mul_of_nonneg_right hk hn]

#print axioms square_dilation
#print axioms normalization_error
#print axioms small_cost
end
end Phase
