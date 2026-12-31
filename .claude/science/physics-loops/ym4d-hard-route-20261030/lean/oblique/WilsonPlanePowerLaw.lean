import WilsonPlaneAmplified

/-! Any fixed power strictly below one quarter of the inverse
spacing is allowed, with any fixed nonnegative integer power of K. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Filter

def boost (L K k : ℕ) (r : ℝ) := (K:ℝ)^k * ((L:ℝ)^K)^r

variable (L : ℕ) (k : ℕ) (r : ℝ) (h : 1 < L)

include h in
theorem boost_eq (b : ℝ) (n : ℕ) :
    b * n * (boost L n k r)^4 / (L:ℝ)^n =
      b * ((n:ℝ)^(k*4+1) / ((L:ℝ)/(L:ℝ)^(r*4))^n) := by
  have p : 0 < (L:ℝ) := by exact_mod_cast (show 0 < L by omega)
  have c : (((L:ℝ)^n)^r)^4 = ((L:ℝ)^(r*4))^n := by
    rw [← Real.rpow_mul_natCast (pow_nonneg p.le n),
      ← Real.rpow_natCast_mul p.le,← Real.rpow_mul_natCast p.le]
    push_cast
    rw [mul_comm (n:ℝ)]
  unfold boost
  rw [mul_pow,c,div_pow,div_div_eq_mul_div,pow_succ (n:ℝ) (k*4),pow_mul (n:ℝ) k 4]
  ring

include h in
theorem boost_limit (hr : r < 1/4) (b : ℝ) :
    Tendsto (fun n : ℕ => b*n*(boost L n k r)^4/(L:ℝ)^n) atTop (nhds 0) := by
  have p : 1 < (L:ℝ) := by exact_mod_cast h
  have u : 1 < (L:ℝ)/(L:ℝ)^(r*4) := by
    rw [one_lt_div (Real.rpow_pos_of_pos (zero_lt_one.trans p) _)]
    simpa only [Real.rpow_one] using Real.rpow_lt_rpow_of_exponent_lt p
      (show r*4 < 1 by linarith)
  simp only [boost_eq L k r h]
  simpa only [mul_zero] using
    (tendsto_pow_const_div_const_pow_of_one_lt (k*4+1) u).const_mul b

#print axioms boost_eq
#print axioms boost_limit
end ObliqueWilson.Time.Tangent
