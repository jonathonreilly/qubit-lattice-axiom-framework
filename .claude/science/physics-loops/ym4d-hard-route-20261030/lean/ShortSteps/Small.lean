import Moment

namespace GapChain.ShortSteps
open Wilson
noncomputable section

theorem site_count (a : ℕ) :
    (Fintype.card (Site (sides a (cube 6))) : ℝ) = (a:ℝ)*6^3 := by
  unfold Site
  rw [Fintype.card_pi]
  simp only [Fintype.card_fin, Fin.prod_univ_four]
  change ((a*6*6*6 : ℕ) : ℝ) = _
  push_cast
  ring

theorem small_ratio {β : ℝ} (hβ : 0 ≤ β) (h : β ≤ 1/2000) :
    Z β 3 (cube 6)^2 ≤ (1+1/80) * Z β 6 (cube 6) := by
  have ht : ∀ j : Dir, 0 < j → 2 ∣ sides 3 (cube 6) j ∧ 2 ≤ sides 3 (cube 6) j := by
    decide +kernel
  have hd : ∀ j : Dir, 2 ≤ sides 6 (cube 6) j := by decide +kernel
  have hu := partition_upper β ht
  have hl := jensen β (sides 6 (cube 6))
  rw [site_count] at hu
  rw [mean_action hd, site_count] at hl
  have hsq : 46656*β^2 ≤ 1/81 := by nlinarith [mul_nonneg (sub_nonneg.mpr h) (add_nonneg hβ
    (by norm_num : (0:ℝ) ≤ 1/2000))]
  have hsmall : Real.exp (46656*β^2) ≤ 1+1/80 := by
    refine (Real.exp_bound_div_one_sub_of_interval (by positivity) (by linarith)).trans ?_
    rw [div_le_iff₀ (by linarith)]
    linarith
  refine (pow_le_pow_left₀ (partition_pos _ _).le hu 2).trans ?_
  rw [← Real.exp_nat_mul, show (↑(2:ℕ) : ℝ) * ((-6*β+36*β^2)*((↑(3:ℕ):ℝ)*6^3)) =
    46656*β^2 + -β * (6 * ((↑(6:ℕ):ℝ)*6^3)) by push_cast; ring, Real.exp_add]
  exact mul_le_mul hsmall hl (Real.exp_pos _).le (by norm_num)

#print axioms site_count
#print axioms small_ratio
end
end GapChain.ShortSteps
