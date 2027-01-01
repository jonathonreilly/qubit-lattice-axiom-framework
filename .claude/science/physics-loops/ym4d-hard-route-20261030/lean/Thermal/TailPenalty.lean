import Mathlib

namespace GapChain.Thermal
open Real
noncomputable section

/-- Half the relative entropy integrand for nonnormalized squared amplitudes. -/
def scalarLoss (a b : ℝ) := a^2*(Real.log a - Real.log b) - (a^2-b^2)/2

/-- Only underestimating the amplitude can incur an extra charge. -/
def tailPenalty (a b : ℝ) :=
  max (3/2*(a-b)^2) (a^2*(Real.log a - Real.log b - 1/6))

theorem loss_floor {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    (a-b)^2/2 ≤ scalarLoss a b := by
  have he := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (div_pos hb ha)) (sq_nonneg a)
  rw [Real.log_div hb.ne' ha.ne',mul_sub _ _ (1:ℝ),show a^2*(b/a) = a*b by field_simp] at he
  unfold scalarLoss
  linarith only [he]

theorem loss_near {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (h : 4*a ≤ 5*b) :
    scalarLoss a b ≤ 3/2*(a-b)^2 := by
  let x := Real.sqrt (a/b)
  have hx : 0 < x := Real.sqrt_pos.mpr (div_pos ha hb)
  have he : x^2 = a/b := Real.sq_sqrt (div_pos ha hb).le
  have hu : 4*x^2 ≤ 5 := by
    rw [he,← mul_div_assoc,div_le_iff₀ hb]
    exact h
  have hx' : x ≤ 2 := by nlinarith
  have hp : 0 ≤ 1+2*x-2*x^3 := by
    linarith only [mul_le_mul_of_nonneg_left hu hx.le,hx']
  have hl : Real.log a - Real.log b ≤ 2*(x-1) := by
    rw [← Real.log_div ha.ne' hb.ne',← he,Real.log_pow]
    push_cast
    linarith only [Real.log_le_sub_one_of_pos hx]
  have hd := mul_le_mul_of_nonneg_left hl (sq_nonneg a)
  have hw : 0 ≤ b^2 * (x-1)^2 * (1+2*x-2*x^3) :=
    mul_nonneg (mul_nonneg (sq_nonneg _) (sq_nonneg _)) hp
  unfold scalarLoss
  rw [show a = x^2*b by rw [he,div_mul_cancel₀ _ hb.ne']] at hd ⊢
  linarith only [hd,hw]

theorem penalty_sandwich {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    scalarLoss a b ≤ tailPenalty a b ∧ tailPenalty a b ≤ 3*scalarLoss a b := by
  constructor
  · rcases le_total (4*a) (5*b) with h|h
    · exact (loss_near ha hb h).trans (le_max_left _ _)
    apply le_trans _ (le_max_right _ _)
    unfold scalarLoss
    linarith only [pow_le_pow_left₀ (by positivity) h 2,sq_nonneg b]
  · have hl := loss_floor ha hb
    unfold scalarLoss at *
    exact max_le (by linarith only [hl]) (by linarith only [hl,sq_nonneg (2*a-3*b)])

#print axioms loss_floor
#print axioms loss_near
#print axioms penalty_sandwich
end
end GapChain.Thermal
