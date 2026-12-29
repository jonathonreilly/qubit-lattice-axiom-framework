import Mathlib

/-! Spectral test on successive correlation drops. The sequence
of lags may depend on the reading. The zero-energy atom cancels. -/
open Real Set MeasureTheory Filter
namespace Collective
noncomputable section

theorem lagAmplify {x q : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1)
    (hq : 0 < q) (hq' : q ≤ 1) (n : ℕ) :
    n * q^n * ((1-x)*(max (x-q) 0)^2) ≤
      q * (x^(n+1)-q*x^n)*(1-x) + q^(n+1) := by
  have h : n * q^n * (max (x-q) 0)^2 ≤ q*(x^n-q^n)*(x-q) := by
    rcases le_total x q with l | l
    · rw [max_eq_right (sub_nonpos.mpr l)]
      have w := mul_nonneg_of_nonpos_of_nonpos
        (mul_nonpos_of_nonneg_of_nonpos hq.le
          (sub_nonpos.mpr (pow_le_pow_left₀ hx l n))) (sub_nonpos.mpr l)
      simpa using w
    rw [max_eq_left (sub_nonneg.mpr l)]
    have t : n * q^n * (x-q) ≤ q*(x^n-q^n) := by
      induction n with
      | zero => simp
      | succ n ih =>
        rw [Nat.cast_succ, pow_succ, pow_succ]
        have c := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hq.le l n)
          (mul_nonneg hq.le (sub_nonneg.mpr l))
        linarith only [mul_le_mul_of_nonneg_left ih hq.le,c]
    linarith only [mul_le_mul_of_nonneg_right t (sub_nonneg.mpr l)]
  have a := mul_le_mul_of_nonneg_right h (sub_nonneg.mpr hx')
  have c : (q-x)*(1-x) ≤ 1 := by
      nlinarith only [show 0 ≤ x*(1-x) by exact mul_nonneg hx (sub_nonneg.mpr hx'),
        mul_le_mul_of_nonneg_right hq' (sub_nonneg.mpr hx'), hx]
  have d := mul_le_mul_of_nonneg_left c (pow_nonneg hq.le (n+1))
  rw [pow_succ] at d
  rw [pow_succ x n, pow_succ q n]
  linarith only [a,d]

variable (μ : Measure ℝ) [IsFiniteMeasure μ]

def corr (n : ℕ) : ℝ := ∫ E, exp (-E) ^ n ∂μ
def dropAt (n : ℕ) : ℝ := corr μ n - corr μ (n+1)
def lagWeight (q E : ℝ) := (1-exp (-E))*(max (exp (-E)-q) 0)^2

variable {μ} (spec : ∀ᵐ E ∂μ, 0 ≤ E)
include spec

theorem corrIntegrable (n : ℕ) :
    Integrable (fun E : ℝ => exp (-E) ^ n) μ := by
  refine (integrable_const (μ := μ) (1:ℝ)).mono' (by fun_prop) ?_
  filter_upwards [spec] with E h
  rw [Real.norm_eq_abs, abs_of_pos (by positivity)]
  exact pow_le_one₀ (exp_pos _).le (exp_le_one_iff.mpr (by linarith))

theorem dropIntegral (n : ℕ) :
    dropAt μ n = ∫ E, exp (-E)^n * (1-exp (-E)) ∂μ := by
  unfold dropAt corr
  rw [← integral_sub (corrIntegrable spec n) (corrIntegrable spec (n+1))]
  apply integral_congr_ae
  filter_upwards with E
  rw [pow_succ]
  ring

theorem dropIntegrable (n : ℕ) :
    Integrable (fun E : ℝ => exp (-E)^n * (1-exp (-E))) μ := by
  have h := (corrIntegrable spec n).sub (corrIntegrable spec (n+1))
  refine h.congr ?_
  filter_upwards with E
  change exp (-E)^n - exp (-E)^(n+1) = _
  rw [pow_succ]
  ring

theorem lagIntegrable {q : ℝ} (hq : 0 < q) : Integrable (lagWeight q) μ := by
  refine (integrable_const (μ := μ) (1:ℝ)).mono' (by unfold lagWeight; fun_prop) ?_
  filter_upwards [spec] with E h
  have t := exp_le_one_iff.mpr (show -E ≤ 0 by linarith)
  have u : max (exp (-E)-q) 0 ≤ 1 := max_le (by linarith) zero_le_one
  rw [Real.norm_eq_abs, abs_of_nonneg (show 0 ≤ lagWeight q E from
    mul_nonneg (sub_nonneg.mpr t) (sq_nonneg _))]
  exact mul_le_one₀ (by linarith [exp_pos (-E)]) (sq_nonneg _)
    (pow_le_one₀ (le_max_right _ _) u)

theorem lagOne (n : ℕ) {q : ℝ} (hq : 0 < q) (hq' : q ≤ 1)
    (test : dropAt μ (n+1) ≤ q * dropAt μ n) :
    (n:ℝ) * (∫ E, lagWeight q E ∂μ) ≤ q * μ.real univ := by
  have iw := lagIntegrable spec hq
  have ic := (dropIntegrable spec (n+1)).const_mul q
  have id := (dropIntegrable spec n).const_mul (q^2)
  have sub : Integrable (fun E : ℝ => q*(exp (-E)^(n+1)*(1-exp (-E))) -
      q^2*(exp (-E)^n*(1-exp (-E)))) μ := ic.sub id
  have est :
      (∫ E, n*q^n * lagWeight q E ∂μ) ≤
      ∫ E, q*(exp (-E)^(n+1)*(1-exp (-E))) -
            q^2*(exp (-E)^n*(1-exp (-E))) + q^(n+1) ∂μ := by
    refine integral_mono_ae (iw.const_mul _) ((ic.sub id).add (integrable_const _)) ?_
    filter_upwards [spec] with E h
    have t := exp_le_one_iff.mpr (show -E ≤ 0 by linarith)
    refine (lagAmplify (exp_pos _).le t hq hq' n).trans_eq ?_
    ring
  rw [integral_const_mul, integral_add sub (integrable_const _),
      integral_sub ic id, integral_const_mul, integral_const_mul,
      ← dropIntegral spec, ← dropIntegral spec, integral_const, smul_eq_mul,
      pow_succ q n] at est
  apply le_of_mul_le_mul_left _ (pow_pos hq n)
  linarith only [mul_le_mul_of_nonneg_left test hq.le, est]

#print axioms lagAmplify
#print axioms corrIntegrable
#print axioms dropIntegral
#print axioms dropIntegrable
#print axioms lagIntegrable
#print axioms lagOne
end
end Collective
