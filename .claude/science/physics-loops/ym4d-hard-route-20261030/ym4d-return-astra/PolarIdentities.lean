import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Symbolic checks for the dyadic polar step in FINISH row 1963.
    The quaternion formulas and the measure arguments are in the research note. -/

namespace PolarReturn

def normASq (u v : ℝ) : ℝ :=
  (1 - 2 * u) ^ 2 + 4 * u * (1 - u) * (1 - v) * (1 - u * v)

def normBSq (u v : ℝ) : ℝ :=
  1 - 4 * u * v * (1 - v)

def imagASq (u v : ℝ) : ℝ :=
  4 * u * (1 - u) * (1 - v) * (1 - u * v)

def imagBSq (u v : ℝ) : ℝ :=
  4 * v * (1 - v) * (1 - u)

theorem normA_identity (u v : ℝ) :
    normASq u v = (1 - 2 * (u * v)) ^ 2 + 4 * u ^ 3 * v * (1 - v) := by
  unfold normASq
  ring

theorem normB_identity (u v : ℝ) :
    normBSq u v = (1 - 2 * v) ^ 2 + imagBSq u v := by
  unfold normBSq imagBSq
  ring

theorem ratio_identity (u v : ℝ) :
    imagASq u v * v = imagBSq u v * u * (1 - u * v) := by
  unfold imagASq imagBSq
  ring

theorem factor_decreases_cross (p t : ℝ) (hpt : p ≤ t) (ht : 2 * t ≤ 1) :
    (1 - 2 * t) ^ 2 * (1 - p) ≤ (1 - 2 * p) ^ 2 * (1 - t) := by
  have hp0 : 0 ≤ 1 - 2 * p := by linarith
  have ht0 : 0 ≤ 1 - 2 * t := by linarith
  have hsum : 0 ≤ (1 - 2 * p) * (1 - 2 * t) + (1 - 2 * p) + (1 - 2 * t) :=
    add_nonneg (add_nonneg (mul_nonneg hp0 ht0) hp0) ht0
  have hprod := mul_nonneg (sub_nonneg.mpr hpt) hsum
  nlinarith only [hprod]

theorem sharp_factor (p t aSq bSq : ℝ) (hpt : p ≤ t) (ht : 2 * t ≤ 1)
    (ha : (1 - 2 * p) ^ 2 ≤ aSq) (hb : bSq ≤ 1) :
    ((1 - 2 * t) ^ 2 * (1 - p)) * bSq ≤ aSq * (1 - t) := by
  have hp1 : 0 ≤ 1 - p := by linarith
  have ht1 : 0 ≤ 1 - t := by linarith
  calc
    ((1 - 2 * t) ^ 2 * (1 - p)) * bSq ≤ ((1 - 2 * t) ^ 2 * (1 - p)) * 1 :=
      mul_le_mul_of_nonneg_left hb (mul_nonneg (sq_nonneg _) hp1)
    _ = (1 - 2 * t) ^ 2 * (1 - p) := mul_one _
    _ ≤ (1 - 2 * p) ^ 2 * (1 - t) := factor_decreases_cross p t hpt ht
    _ ≤ aSq * (1 - t) := mul_le_mul_of_nonneg_right ha ht1


theorem label_identity (y h : ℝ) :
    (y - 2 * h) ^ 2 = (y - 3 * h) * (y - h) + h ^ 2 := by
  ring

theorem critical_error_budget (e : ℝ) :
    (1 + 288 * e) * (1 - 290 * e) ≤ 1 - 2 * e := by
  nlinarith only [sq_nonneg e]

#print axioms normA_identity
#print axioms normB_identity
#print axioms ratio_identity
#print axioms factor_decreases_cross
#print axioms sharp_factor
#print axioms label_identity
#print axioms critical_error_budget

end PolarReturn
