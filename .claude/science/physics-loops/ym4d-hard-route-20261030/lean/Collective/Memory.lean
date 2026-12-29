import Comparison

/-! Closing a trace and forgetting a distant initial condition
by the same exchange of two kernel exits. -/
open Finset MeasureTheory Real
namespace Collective
noncomputable section

theorem logRatio {x y ε : ℝ} (hx : 0 < x) (hy : 0 < y) (he : 0 ≤ ε)
    (up : x ≤ (1+ε)*y) (down : y ≤ (1+ε)*x) :
    |log x - log y| ≤ ε := by
  have h : 0 < 1+ε := by linarith
  have l := Real.log_le_sub_one_of_pos h
  have p := log_le_log hx up
  have q := log_le_log hy down
  rw [log_mul h.ne' hy.ne'] at p
  rw [log_mul h.ne' hx.ne'] at q
  rw [abs_le]
  constructor <;> linarith

/-- μ contains the rest of the paths. It may correlate all four
arguments. The mass identities describe the two choices of exit. -/
theorem Cross.exchange {Ω X Y : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) (a b : Ω → X) (u v : Ω → Y) {K : X → Y → ℝ} {ε : ℝ}
    (h : Cross K ε) (he : 0 ≤ ε)
    (ij : Integrable (fun t => K (a t) (u t) * K (b t) (v t)) μ)
    (isw : Integrable (fun t => K (a t) (v t) * K (b t) (u t)) μ)
    {J S : ℝ} (hj : 0 < J) (hs : 0 < S)
    (orig : (∫ t, K (a t) (u t) * K (b t) (v t) ∂μ) = J)
    (swap : (∫ t, K (a t) (v t) * K (b t) (u t) ∂μ) = S) :
    |log J - log S| ≤ ε := by
  apply logRatio hj hs he
  · rw [← orig, ← swap, ← integral_const_mul]
    apply integral_mono ij (isw.const_mul _)
    intro t
    simpa only [mul_assoc] using h (a t) (b t) (u t) (v t)
  · rw [← orig, ← swap, ← integral_const_mul]
    apply integral_mono isw (ij.const_mul _)
    intro t
    simpa only [mul_assoc] using h (a t) (b t) (v t) (u t)

/-- L is log open mass from a fixed start. S and U are log masses
on the short window, respectively without and with the next step.
C is the log trace. -/
theorem memory (p : ℕ) (L S U : ℕ → ℝ) (C ε : ℝ)
    (seam : |L p - (L 0 + C)| ≤ ε)
    (step : ∀ i < p, |L (i+1) + S i - (L i + U i)| ≤ ε) :
    |C - ∑ i ∈ range p, (U i - S i)| ≤ (p+1:ℝ)*ε := by
  have h : |∑ i ∈ range p, ((L (i+1) - L i) - (U i - S i))| ≤ (p:ℝ)*ε := by
    refine (abs_sum_le_sum_abs _ _).trans ?_
    calc
      _ ≤ ∑ _i ∈ range p, ε := by
        refine sum_le_sum fun i hi => ?_
        rw [show L (i+1) - L i - (U i - S i) = L (i+1) + S i - (L i + U i) by ring]
        exact step i (mem_range.mp hi)
      _ = _ := by rw [sum_const, card_range, nsmul_eq_mul]
  rw [sum_sub_distrib, sum_range_sub] at h
  rw [abs_le] at seam h ⊢
  constructor <;> linarith

#print axioms logRatio
#print axioms Cross.exchange
#print axioms memory
end
end Collective

namespace Collective
noncomputable section

/-- Failed windows need only a safe lower bound on the next mass.
Start the period at any successful seam. -/
theorem memoryUpper (p : ℕ) (L Z : ℕ → ℝ) (C ε : ℝ)
    (seam : L p - (L 0 + C) ≤ ε)
    (step : ∀ i < p, Z i ≤ L (i+1) - L i + ε) :
    (∑ i ∈ range p, Z i) - C ≤ (p+1:ℝ)*ε := by
  have b := sum_le_sum (s := range p) fun i hi => step i (mem_range.mp hi)
  rw [sum_add_distrib, sum_range_sub, sum_const, card_range, nsmul_eq_mul] at b
  linarith

/-- After integrating the exterior law, U is the uniform log error
and δ an upper bound on the original probability of a failed window. -/
theorem partitionError {Z W U δ : ℝ} (hz : 0 < Z) (hw : 0 < W)
    (hd : 0 ≤ δ) (small : δ ≤ 1/2)
    (upper : W ≤ exp U * Z) (lower : exp (-U)*(1-δ)*Z ≤ W) :
    |log W - log Z| ≤ U+2*δ := by
  have pos : 0 < 1-δ := by linarith
  have e : exp (-(2*δ)) ≤ 1-δ := by
    rw [exp_neg, inv_le_iff_one_le_mul₀ (exp_pos _)]
    nlinarith [mul_le_mul_of_nonneg_right (add_one_le_exp (2*δ)) pos.le]
  have l : exp (-U - 2*δ)*Z ≤ W := by
    rw [sub_eq_add_neg, exp_add]
    exact (mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left e (exp_pos _).le) hz.le).trans lower
  have b := log_le_log hw upper
  have a := log_le_log (by positivity) l
  rw [log_mul (exp_pos _).ne' hz.ne', log_exp] at a b
  rw [abs_le]
  constructor <;> linarith

#print axioms memoryUpper
#print axioms partitionError
end
end Collective
