import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

def gain (x : ℝ) := 2*x - x^2

def clipFactor (d u : ℝ) := Real.sqrt (max u 0) / max u d

theorem gain_le (x : ℝ) : gain x ≤ 1 := by
  unfold gain
  nlinarith [sq_nonneg (1 - x)]

theorem gain_nonpos {x : ℝ} (hx : x ≤ 0) : gain x ≤ 0 := by
  unfold gain
  nlinarith [sq_nonneg x]

theorem clipped {d : ℝ} (hd : 0 < d) (x : ℝ) :
    0 ≤ clipFactor d x ^ 2 * x ∧ clipFactor d x ^ 2 * x ≤ 1 ∧
      (d ≤ x → clipFactor d x ^ 2 * x = 1) := by
  unfold clipFactor
  rcases le_total x 0 with hx | hx
  · simp [max_eq_right hx,not_le.mpr (hx.trans_lt hd)]
  rw [max_eq_left hx,div_pow,Real.sq_sqrt hx,div_mul_eq_mul_div,← sq]
  have hp : 0 < max x d := lt_of_lt_of_le hd (le_max_right _ _)
  refine ⟨by positivity, (div_le_one (pow_pos hp 2)).mpr
    (pow_le_pow_left₀ hx (le_max_left _ _) 2), fun h => ?_⟩
  rw [max_eq_left h,div_self (pow_pos (hd.trans_le h) 2).ne']

theorem near_gain {u v ε : ℝ} (he : ε ≤ 1) (hl : 0 ≤ v) (hh : v ≤ 1)
    (hw : |u-v| ≤ ε) : v ≤ gain u + 3*ε := by
  have hm : |u-v| ≤ 1 := hw.trans he
  have hs := mul_le_mul_of_nonneg_left hm (abs_nonneg (u-v))
  rw [← sq,sq_abs,mul_one] at hs
  unfold gain
  nlinarith only [hs.trans hw,mul_nonneg hl (sub_nonneg.mpr hh),
    mul_le_mul_of_nonneg_right (abs_le.mp hw).1 (sub_nonneg.mpr hh),
    mul_nonneg ((abs_nonneg _).trans hw) hl]

#print axioms gain_le
#print axioms gain_nonpos
#print axioms clipped
#print axioms near_gain
end
end Phase
