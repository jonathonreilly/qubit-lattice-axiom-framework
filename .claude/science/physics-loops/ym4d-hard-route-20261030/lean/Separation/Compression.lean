import Mathlib

/-! The pass probability changes the normalization of the retained
mean. Erasing the pass bit can lose information on a rare fibre. -/
open MeasureTheory
namespace Separation
noncomputable section

/-- Variance splitting on one retained fibre. a is the mean on the
passing part and p is its probability. b is the mean on the rest. -/
theorem splitMean (p a b : ℝ) :
    p*a^2 + (1-p)*b^2 =
    (p*a+(1-p)*b)^2 + p*(1-p)*(a-b)^2 := by ring

/-- Squared norm captured by the map to the retained space that
discards failures and uses the square root of the passing weight. -/
theorem compress {p : ℝ} (hp : 0 ≤ p) (a : ℝ) :
    (Real.sqrt p*a)^2 = p*a^2 := by rw [mul_pow,Real.sq_sqrt hp]

/-- An observation of probability p, passing conditionally with
probability p, carries a test of amplitude 1/p on its passing part.
The rest of the experiment passes with value zero. -/
theorem rare {p : ℝ} (h : 0 < p) (h1 : p ≤ 1) :
    p*(1-p) ≤ p ∧ p*(p*(1/p)^2) = 1 ∧
    p*(p*(1-p)*(1/p - 0)^2) = 1-p ∧ 0 ≤ 1-p := by
  refine ⟨by nlinarith, ?_, ?_, by linarith⟩ <;> field_simp
  ring

/-- Uniform control of the energy loss after propagation, by
summing the nonincreasing spectral increments of a contraction. -/
theorem powerCost {x : ℝ} (hx : 0 ≤ x) (hu : x ≤ 1) (l : ℕ) :
    (l:ℝ) * (1-x) * x^l ≤ 1 - x^l := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [Nat.cast_succ, pow_succ]
    have m := mul_le_mul_of_nonneg_left hu
      (by have : 0 ≤ 1-x := sub_nonneg.mpr hu
          positivity : 0 ≤ ((l:ℝ)+1)*(1-x)*x^l)
    linarith

#print axioms splitMean
#print axioms rare
#print axioms powerCost
end
end Separation
