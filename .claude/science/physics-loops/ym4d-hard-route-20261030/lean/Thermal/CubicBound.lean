import Thermal.WindingScale
import Thermal.Crossings

/-! A single excited level suffices to bound the first crossing. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps
noncomputable section

theorem cubic_scale {A x : ℝ} (ha : 1 ≤ A) (hx : 0 < x) (hl : 1 ≤ Real.log x) :
    let b := (32*A)^2 * x^3 * Real.log x
    0 < b ∧ 1 ≤ Real.log b ∧ 4*A*x^3 * Real.log b ≤ b := by
  have hp : 0 < A := by linarith
  have hn : 0 < Real.log x := by linarith
  have hh : 0 < 32*A := by positivity
  have he := Real.log_mul (by positivity : (32*A)^2*x^3 ≠ 0) hn.ne'
  rw [Real.log_mul (by positivity : (32*A)^2 ≠ 0) (by positivity : x^3 ≠ 0),
    Real.log_pow,Real.log_pow] at he
  push_cast at he
  have h₁ := Real.log_nonneg (by linarith : 1 ≤ 32*A)
  have h₂ := Real.log_nonneg hl
  have hu := Real.log_le_sub_one_of_pos hh
  have hv := Real.log_le_sub_one_of_pos hn
  refine ⟨by positivity,by linarith,?_⟩
  have hs : Real.log ((32*A)^2*x^3*Real.log x) ≤ 128*A*Real.log x := by
    linarith only [he,hu,hv,hl,mul_le_mul_of_nonneg_left hl hp.le,
      mul_le_mul_of_nonneg_right ha hn.le]
  linarith only [mul_le_mul_of_nonneg_left hs (by positivity : 0 ≤ 4*A*x^3),
    show 0 ≤ A^2*x^3*Real.log x by positivity]

theorem one_level {B : BoxSpectrum} {n : ℕ} (hn : 3 ≤ n)
    (h : ∃ i, Real.exp (-(1/(n:ℝ))) < B.ratio i) :
    1/42 < B.thermal n := by
  obtain ⟨i,hi⟩ := h
  have hn0 : 0 < n := by omega
  have he := pow_lt_pow_left₀ hi (Real.exp_pos _).le hn0.ne'
  rw [← Real.exp_nat_mul,show (n:ℝ) * -(1/(n:ℝ)) = -1 by field_simp,Real.exp_neg] at he
  refine lt_of_le_of_lt ?_ (he.trans_le (B.member_le hn i))
  rw [← one_div]
  exact one_div_le_one_div_of_le (Real.exp_pos _) (by linarith [Real.exp_one_lt_d9])

theorem first_cubic :
    ∃ C : ℝ, 0 < C ∧ ∀ τ : ℕ → ℝ, firstTimes τ → ∀ k : ℕ,
      τ k ≤ C * (size k : ℝ)^3 * Real.log (size k) := by
  obtain ⟨A,ha,hs⟩ := winding_ratio
  have hp : 0 < A := by linarith
  refine ⟨(32*A)^2,by positivity,?_⟩
  intro τ hτ k
  let n := size k
  have hn : 800 ≤ n := (sizes k).1
  have hx : (800:ℝ) ≤ n := by exact_mod_cast hn
  have hn3 : 3 ≤ n := by omega
  have hn0 : (0:ℝ) < n := by linarith
  have hl : 1 ≤ Real.log n :=
    (Real.le_log_iff_exp_le hn0).mpr (by linarith [Real.exp_one_lt_d9])
  let b := (32*A)^2 * (n:ℝ)^3 * Real.log n
  obtain ⟨hb,h₁,he⟩ := cubic_scale ha hn0 hl
  have hh := hs (2*n) (by omega) b hb h₁ (1/n) (by positivity)
    ((div_le_iff₀ hn0).mpr (by linarith)) (by
      rw [← mul_div_assoc, mul_one,le_div_iff₀ hn0]
      push_cast
      unfold b
      linarith only [he])
  by_contra! hf
  have hhigh : pressure n b ≤ Real.log (1+1/22) :=
    le_trans ((hτ k).2.2 b hb hf).le
      (Real.log_le_log (by norm_num : (0:ℝ) < 65/64) (by norm_num : (65/64:ℝ) ≤ 1+1/22))
  have hu : ((torusData b hb).spectrum (cube (2*n))).thermal n ≤ 1/42 :=
    invert hn3 ((test_iff b hb hn3 (by norm_num : (0:ℝ) ≤ 1/22)).mp hhigh)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  exact (one_level hn3 hh).not_ge hu

#print axioms cubic_scale
#print axioms one_level
#print axioms first_cubic
end
end GapChain.Thermal
