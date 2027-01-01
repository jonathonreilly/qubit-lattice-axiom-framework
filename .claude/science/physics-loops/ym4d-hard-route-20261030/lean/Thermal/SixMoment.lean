import Thermal.CoshRemainder
import Thermal.SixDiagonal
import Thermal.Strong

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable (u v : Slice sixBox)

theorem gauge_identity (β : ℝ) :
    (∫ g, temporal β sixBox (u,gaugeAction sixBox (v,g)) ∂gaugeHaar sixBox) =
    minor β sixBox * evenMean u v β := by
  rw [← exp_even,← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun g => ?_)
  change Real.exp (-β * ∑ e, (1-mark u v e g)) =
    Real.exp (-β * Fintype.card LinkSix) * Real.exp (β * gaugeSum u v g)
  rw [← Real.exp_add,Finset.sum_sub_distrib,Finset.sum_const,Finset.card_univ,
    nsmul_eq_mul,gaugeSum]
  congr 1
  ring

theorem even_ceiling : evenMean u v (1/32) ≤ 7 := by
  have he (i) : 2 ∣ spatialSides sixBox i ∧ 2 ≤ spatialSides sixBox i := by
    rw [side_six]; decide
  have h := gauge_upper (1/32) he u v
  rw [gauge_identity] at h
  apply le_of_mul_le_mul_left _ (show 0 < minor (1/32) sixBox from Real.exp_pos _)
  refine h.trans ?_
  unfold minor sixBox
  rw [edge_six,← div_le_iff₀' (Real.exp_pos _),← Real.exp_sub]
  norm_num
  have ht : Real.exp 2 ≤ (2.72:ℝ)^2 := by
    rw [show (2:ℝ) = 1+1 by norm_num,Real.exp_add,← sq]
    exact pow_le_pow_left₀ (Real.exp_pos _).le (by linarith [Real.exp_one_lt_d9]) _
  have hh := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (2-243/128)) (Real.exp_pos (243/128)).le
  rw [← Real.exp_add,add_sub_cancel] at hh
  linarith only [hh,ht]

def baseline (β : ℝ) := 1 + β^2 / 2 * (Fintype.card LinkSix * traceMoment)

theorem baseline_ge (β : ℝ) : 1 ≤ baseline β := by
  have h := traceMoment_pos
  exact le_add_of_nonneg_right (by positivity)

theorem baseline_integral (β : ℝ) :
    (∫ g, 1 + (β * gaugeSum u v g)^2/2 ∂gaugeHaar sixBox) = baseline β := by
  have hi := ((continuous_gaugeSum u v).pow 2).integrable_of_hasCompactSupport
    (μ := gaugeHaar sixBox) (HasCompactSupport.of_compactSpace _)
  have hh : Integrable (fun g => β^2 * (gaugeSum u v g)^2/2) (gaugeHaar sixBox) :=
    (hi.const_mul _).div_const _
  simp_rw [mul_pow]
  rw [integral_add (integrable_const _) hh,integral_const,probReal_univ,one_smul,
    integral_div,integral_const_mul,gaugeSum_square,baseline]
  ring

#print axioms gauge_identity
#print axioms even_ceiling
#print axioms baseline_ge
#print axioms baseline_integral
end
end GapChain.Thermal
