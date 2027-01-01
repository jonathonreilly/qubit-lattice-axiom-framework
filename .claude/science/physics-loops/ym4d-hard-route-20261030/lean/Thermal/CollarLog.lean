import Thermal.CollarDefect

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

theorem collar_log_side {x y L : ℝ} (hy : 0 < y) (he : y ≤ x)
    (h : x ≤ Real.exp L * y) :
    (Real.log x - Real.log y) * (x+y) ≤ (L+2)*(x-y) := by
  have hx := hy.trans_le he
  have ha := Real.log_le_sub_one_of_pos (div_pos hx hy)
  rw [Real.log_div hx.ne' hy.ne'] at ha
  have ht := Real.log_le_log hx h
  rw [Real.log_mul (Real.exp_pos _).ne' hy.ne',Real.log_exp] at ht
  have hd := (le_div_iff₀ hy).mp (show Real.log x - Real.log y + 1 ≤ x/y by linarith)
  linarith only [hd,mul_le_mul_of_nonneg_right ht (sub_nonneg.mpr he)]

theorem collar_log {x y L a : ℝ} (hx : 0 < x) (hy : 0 < y) (hl : 0 ≤ L)
    (h1 : x ≤ Real.exp L * y) (h2 : y ≤ Real.exp L * x)
    (hd : |x-y| ≤ a * (x+y)) :
    |Real.log x - Real.log y| ≤ (L+2)*a := by
  have H : |Real.log x - Real.log y| * (x+y) ≤ (L+2)*|x-y| := by
    rcases le_total y x with h|h
    · rw [abs_of_nonneg (sub_nonneg.mpr h),
        abs_of_nonneg (sub_nonneg.mpr (Real.log_le_log hy h))]
      exact collar_log_side hy h h1
    rw [abs_sub_comm x,abs_sub_comm (Real.log x),add_comm x y,
      abs_of_nonneg (sub_nonneg.mpr h),
      abs_of_nonneg (sub_nonneg.mpr (Real.log_le_log hx h))]
    exact collar_log_side hx h h2
  apply le_of_mul_le_mul_right _ (add_pos hx hy)
  rw [mul_assoc]
  exact H.trans (mul_le_mul_of_nonneg_left hd (by positivity))

theorem collar_tails {F G A B C D Z J K : ℝ}
    (hf : 0 ≤ F) (hg : 0 ≤ G) (ha : 0 ≤ A) (hz : 0 < Z) (hj : 0 ≤ J)
    (hk : 1 ≤ K)
    (hl : C*Z ≤ K*(J*F)) (hr : D*Z ≤ K*(G*J)) (hs : B*Z ≤ K*(D*F)) :
    (B*Z + A*J) + (D*F + G*C) ≤ (3*K^2 * (J/Z)) * (A*Z + G*F) := by
  have hk' : 0 ≤ K := zero_le_one.trans hk
  have h2 : K ≤ K^2 := by nlinarith only [hk,hk']
  have h1 : 1 ≤ 3*K^2 := by linarith
  have hD : D*F*Z ≤ K*(G*F*J) := by
    linear_combination F * hr
  have hC : G*C*Z ≤ K*(G*F*J) := by
    linear_combination G * hl
  have hB : B*Z*Z ≤ K^2*(G*F*J) := by
    linear_combination Z * hs + K * hD
  rw [← mul_div_assoc,div_mul_eq_mul_div,le_div_iff₀ hz]
  linarith only [hB,hC,hD,mul_le_mul_of_nonneg_right h2 (by positivity : 0 ≤ G*F*J),
    mul_le_mul_of_nonneg_right h1 (by positivity : 0 ≤ A*Z*J)]

#print axioms collar_log_side
#print axioms collar_log
#print axioms collar_tails
end
end GapChain.Thermal
