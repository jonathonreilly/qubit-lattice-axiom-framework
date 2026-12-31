import WilsonShearMoment

/-! A scalar bound for all nonnegative transfer parameters,
including growing modes. No bound on individual coefficients. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial

def before (j : ℕ) : ℕ := (2^j)^5
def after (j : ℕ) : ℕ := 2*(2^j)^6
def fee (j : ℕ) : ℝ := exp (-(1/2*R j))

theorem long (j : ℕ) {x : ℝ} (h : 0 < x) (b : -(1/2) ≤ R j ^ 4 * log x) :
    (pulse j).eval x ^ 2 ≤ x^(after j) := by
  have q : R (2*j)^2 = R j ^ 4 := by
    unfold R
    rw [mul_comm 2 j,pow_mul]
    ring
  have z : R (2*j)^2 * (-(log x)) ≤ 1/2 := by rw [q]; linarith
  have s := (scale (2*j) z).2
  rw [neg_neg,exp_log h,q,mul_neg,neg_neg] at s
  rw [pulse,eval_pow,← pow_mul]
  have a : 0 ≤ (bend (2*j)).eval x := by
    have t := (scale (2*j) z).1
    rw [neg_neg,exp_log h] at t
    linarith only [t,z]
  refine (pow_le_pow_left₀ a s _).trans_eq ?_
  rw [← exp_nat_mul]
  calc
    _ = exp ((after j:ℝ)*log x) := by unfold after R; push_cast; ring_nf
    _ = _ := by rw [exp_nat_mul,exp_log h]

theorem short (j : ℕ) {x : ℝ} (h : 0 < x) (b : R j ^ 4 * log x ≤ -(1/2)) :
    x^(before j) * ((pulse j).eval x)^2 ≤ fee j := by
  have r := R_pos j
  have l : log x ≤ 0 :=
    nonpos_of_mul_nonpos_right (b.trans (by norm_num)) (pow_pos r 4)
  have u := unit (2*j) h.le ((Real.log_nonpos_iff h.le).mp l)
  rw [pulse,eval_pow]
  apply (mul_le_of_le_one_right (pow_nonneg h.le _) (pow_le_one₀
    (pow_nonneg u.1 _) (pow_le_one₀ u.1 u.2))).trans
  have c : x^(before j) = exp (R j ^ 5 * log x) := by
    rw [show R j ^ 5 = (before j:ℝ) by simp [R,before],exp_nat_mul,exp_log h]
  rw [c,fee]
  exact exp_monotone (by linarith only [mul_le_mul_of_nonneg_left b r.le])

theorem scalar (j : ℕ) (x : ℝ) (h : 0 ≤ x) :
    x^(before j) * ((pulse j).eval x)^2 ≤ x^(before j + after j) + fee j := by
  rcases h.eq_or_lt with e|e
  · subst x
    rw [zero_pow (by unfold before; positivity : before j ≠ 0),zero_mul]
    unfold fee
    positivity
  rcases le_total (-(1/2)) (R j ^ 4 * log x) with b|b
  · rw [pow_add]
    exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_left (long j e b) (by positivity))
      (exp_pos _).le
  exact le_add_of_nonneg_of_le (by positivity) (short j e b)

#print axioms long
#print axioms short
#print axioms scalar
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime
