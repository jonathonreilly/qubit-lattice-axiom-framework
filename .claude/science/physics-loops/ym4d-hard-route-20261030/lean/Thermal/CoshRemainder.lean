import Thermal.SixSigns

/-! Shrinking the argument multiplies the remainder after degree
two of the even series by at most the fourth power of the factor. -/

namespace GapChain.Thermal
open MeasureTheory Wilson
noncomputable section

theorem cosh_tail (x : ℝ) :
    HasSum (fun n : ℕ => x^(2*(n+2)) / ((2*(n+2)).factorial:ℝ))
      (Real.cosh x - (1+x^2/2)) := by
  have h := (hasSum_nat_add_iff' 2).mpr (Real.hasSum_cosh x)
  norm_num [Finset.sum_range_succ,Nat.factorial] at h
  exact h

theorem cosh_remainder {t : ℝ} (ht : 0 ≤ t) (hu : t ≤ 1) (x : ℝ) :
    1+(t*x)^2/2 ≤ Real.cosh (t*x) ∧
    Real.cosh (t*x) ≤ 1+(t*x)^2/2 + t^4*(Real.cosh x - 1) := by
  have hn (y : ℝ) (n : ℕ) : 0 ≤ y^(2*(n+2)) / ((2*(n+2)).factorial:ℝ) := by
    rw [pow_mul]
    positivity
  have he := (cosh_tail (t*x)).nonneg (hn _)
  have hh : Real.cosh (t*x) - (1+(t*x)^2/2) ≤ t^4 * (Real.cosh x - (1+x^2/2)) := by
    refine hasSum_le ?_ (cosh_tail _) ((cosh_tail _).mul_left _)
    intro n
    rw [mul_pow,mul_div_assoc]
    exact mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one ht hu (by omega)) (hn _ _)
  exact ⟨sub_nonneg.mp he,by linarith only [hh,mul_nonneg (pow_nonneg ht 4) (sq_nonneg x)]⟩

def evenMean (u v : Slice sixBox) (t : ℝ) :=
  ∫ g, Real.cosh (t * gaugeSum u v g) ∂gaugeHaar sixBox

theorem exp_even (u v : Slice sixBox) (t : ℝ) :
    (∫ g, Real.exp (t*gaugeSum u v g) ∂gaugeHaar sixBox) = evenMean u v t := by
  obtain ⟨a,ha⟩ := gaugeSum_flip u v
  let f (g) := Real.exp (t * gaugeSum u v g)
  have hi : Integrable f (gaugeHaar sixBox) :=
    (continuous_const.mul (continuous_gaugeSum u v)).rexp.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun g => f (a*g)) (gaugeHaar sixBox) :=
    memLp_one_iff_integrable.mp ((memLp_one_iff_integrable.mpr hi).comp_measurePreserving
      (measurePreserving_mul_left (gaugeHaar sixBox) a))
  have he (g) : Real.cosh (t * gaugeSum u v g) = (f g + f (a*g))/2 := by
    simp only [f,ha,mul_neg,Real.cosh_eq]
  unfold evenMean
  simp_rw [he]
  rw [integral_div,integral_add hi hj,integral_mul_left_eq_self f a]
  unfold f
  ring

#print axioms cosh_tail
#print axioms cosh_remainder
#print axioms exp_even
end
end GapChain.Thermal
