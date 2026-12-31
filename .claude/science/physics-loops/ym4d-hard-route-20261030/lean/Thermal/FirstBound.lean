import Thermal.Growing
import Thermal.Crossings

/-! An upper bound on the locations of first crossings. No
monotonicity of pressure in the coupling is assumed. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps
noncomputable section

theorem crossing_scale {A x : ℝ} (ha : 1 ≤ A) (hx : 0 < x) (hl : 1 ≤ Real.log x) :
    let b := (32*A)^2 * x^4 * Real.log x
    0 < b ∧ 1 ≤ Real.log b ∧ 4*A*x^4 * Real.log b ≤ b := by
  have hp : 0 < A := by linarith
  have hn : 0 < Real.log x := by linarith
  have hh : 0 < 32*A := by positivity
  have he := Real.log_mul (by positivity : (32*A)^2*x^4 ≠ 0) hn.ne'
  rw [Real.log_mul (by positivity : (32*A)^2 ≠ 0) (by positivity : x^4 ≠ 0),
    Real.log_pow,Real.log_pow] at he
  push_cast at he
  have h₁ := Real.log_nonneg (by linarith : 1 ≤ 32*A)
  have h₂ := Real.log_nonneg hl
  have hu := Real.log_le_sub_one_of_pos hh
  have hv := Real.log_le_sub_one_of_pos hn
  refine ⟨by positivity,by linarith,?_⟩
  have hs : Real.log ((32*A)^2*x^4*Real.log x) ≤ 128*A*Real.log x := by
    linarith only [he,hu,hv,hl,mul_le_mul_of_nonneg_left hl hp.le,
      mul_le_mul_of_nonneg_right ha hn.le]
  linarith only [mul_le_mul_of_nonneg_left hs (by positivity : 0 ≤ 4*A*x^4),
    show 0 ≤ A^2*x^4*Real.log x by positivity]

theorem first_bound :
    ∃ C : ℝ, 0 < C ∧ ∀ τ : ℕ → ℝ, firstTimes τ → ∀ k : ℕ,
      τ k ≤ C * (size k : ℝ)^4 * Real.log (size k) := by
  obtain ⟨A,ha,hs⟩ := growing_trace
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
  let b := (32*A)^2 * (n:ℝ)^4 * Real.log n
  obtain ⟨hb,h₁,he⟩ := crossing_scale ha hn0 hl
  have hh := hs (2*n) (by omega) b hb h₁ n hn3 (by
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
  exact hh.not_ge (le_trans (BoxSpectrum.thermal_antitone _ hn3 (by omega)) hu)

#print axioms crossing_scale
#print axioms first_bound
end
end GapChain.Thermal
