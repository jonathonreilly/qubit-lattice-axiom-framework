import Gain

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

def penalty (u v : ℝ) := 1 - 2*v + u^2

def normalizeAt (u : ℝ) := 1 / Real.sqrt (max u (1/2))

theorem normalized {u v r : ℝ} (hv : 0 ≤ v) (hu : v ≤ u) (hr : 0 ≤ r) (hr' : r ≤ 1) :
    normalizeAt u ^ 2 * u ≤ 1 ∧ gain (v - r*u) ≤ normalizeAt u ^ 2 * v + (1-r) := by
  have hp : 0 < max u (1/2) := lt_of_lt_of_le (by norm_num) (le_max_right _ _)
  have hn : 0 ≤ u := hv.trans hu
  rw [normalizeAt,div_pow,one_pow,Real.sq_sqrt hp.le,one_div,
    inv_mul_eq_div,inv_mul_eq_div]
  refine ⟨(div_le_one hp).mpr (le_max_left _ _),?_⟩
  rcases le_total u (1/2) with hs | hs
  · rw [max_eq_right hs]
    unfold gain
    linarith only [sq_nonneg (v-r*u),mul_nonneg hr hn,hr']
  rw [max_eq_left hs] at hp ⊢
  rcases le_total (v-r*u) 0 with hf | hf
  · exact (gain_nonpos hf).trans (add_nonneg (div_nonneg hv hp.le) (sub_nonneg.mpr hr'))
  have ht := (le_div_iff₀ hp).mpr (sub_nonneg.mp hf)
  exact (gain_le _).trans (by linarith only [ht])

theorem penalty_upper {u v a b r ε : ℝ} (hv : 0 ≤ v) (hu : v ≤ u) (hr : 0 ≤ r)
    (hr' : r ≤ 1) (ha : 0 ≤ a) (he : ε ≤ 1)
    (h₀ : |a - normalizeAt u ^ 2 * u| ≤ ε) (h₁ : |b - normalizeAt u ^ 2 * v| ≤ ε) :
    penalty a b ≤ 2 + 2*(1-r) + 5*ε - 2*gain (v-r*u) := by
  obtain ⟨h,g⟩ := normalized hv hu hr hr'
  have hn : 0 ≤ ε := (abs_nonneg _).trans h₀
  have hb : a ≤ 1 + ε := by linarith only [(abs_le.mp h₀).2,h]
  unfold penalty
  linarith only [g,(abs_le.mp h₁).1,pow_le_pow_left₀ ha hb 2,
    mul_le_mul_of_nonneg_left he hn]

theorem penalty_lower {u v r : ℝ} (h : v ≤ r*u) : 1-r^2 ≤ penalty u v := by
  unfold penalty
  linarith only [sq_nonneg (u-r),h]

theorem penalty_nonnegative {u v : ℝ} (h : v ≤ u) : 0 ≤ penalty u v := by
  simpa using penalty_lower (r := 1) (u := u) (v := v) (by simpa using h)

#print axioms normalized
#print axioms penalty_upper
#print axioms penalty_lower
#print axioms penalty_nonnegative
end
end Phase
