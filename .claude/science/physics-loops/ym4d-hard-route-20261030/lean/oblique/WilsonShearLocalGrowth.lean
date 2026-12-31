import WilsonShearLocalConverse

/-! A growing mode can be amplified even when its coefficient
tends to zero exponentially with the radius. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

open Polynomial

theorem grow (m : ℕ) (u : ℝ) :
    1 + R m ^ 2 * u ≤ (bend m).eval (exp u) := by
  induction m with
  | zero =>
    rw [bend,eval_X]
    simp only [R,pow_zero,one_pow,one_mul]
    linarith only [add_one_le_exp u]
  | succ m ih =>
    rw [R_succ,bend,eval_pow,eval_sub,eval_mul,eval_C,eval_one]
    nlinarith only [ih,sq_nonneg ((bend m).eval (exp u) - 1)]

theorem amplify (j : ℕ) : exp (R j * log 2) ≤ response j (-1) := by
  have r := R_pos j
  have h := grow (2*j) (tick j)
  have e : R (2*j)^2 * tick j = 1/(2*R j) := by
    rw [show R (2*j) = R j^2 by unfold R; rw [mul_comm 2 j,pow_mul],tick]
    field_simp
  rw [e] at h
  have q := one_add_mul_le_pow (show -2 ≤ 1/(2*R j) by
    linarith only [show 0 < 1/(2*R j) by positivity]) (2*2^j)
  have c : ((2*2^j:ℕ):ℝ) * (1/(2*R j)) = 1 := by
    push_cast
    unfold R
    field_simp
  rw [c,one_add_one_eq_two] at q
  have a := q.trans (pow_le_pow_left₀ (by positivity) h _)
  have b : exp (R j * log 2) = (2:ℝ)^(2^j:ℕ) := by
    rw [show R j = ((2^j:ℕ):ℝ) by simp [R],exp_nat_mul,exp_log (by norm_num : (0:ℝ)<2)]
  rw [response,pulse,eval_pow,mul_neg_one,neg_neg,← pow_mul,b,
    show ((2^j)^2:ℕ)*2 = (2*2^j)*2^j by ring,pow_mul]
  exact pow_le_pow_left₀ (by norm_num) a _

#print axioms grow
#print axioms amplify
end ObliqueWilson.Time.Shear.Probe.LocalTime
