import Thermal.WindingAction
import Thermal.CubicBound

/-! A quadratic side dependence for the ordinary spectral estimate,
and a cubic upper bound on all first crossings. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps
noncomputable section

theorem quadratic_ratio :
    ∃ K : ℝ, 1 ≤ K ∧ ∀ L : ℕ, 3 ≤ L → ∀ β : ℝ, ∀ hb : 0 < β,
      ∀ r : ℝ, 0 < r → r ≤ 1 → K * (L:ℝ)^2 ≤ β*r →
      ∃ i, Real.exp (-r) < ((torusData β hb).spectrum (cube L)).ratio i := by
  obtain ⟨C,hC,h⟩ := odd_price
  refine ⟨2*C+1,by linarith,?_⟩
  intro L hL β hb r hr hu hk
  have h₀ : (0:ℝ) < L := by exact_mod_cast (by omega : 0 < L)
  have hq : Real.exp (-r) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  have he : r ≤ 2*(1-Real.exp (-r)) := by
    have hx := mul_le_mul_of_nonneg_right (Real.add_one_le_exp r) (Real.exp_pos (-r)).le
    rw [← Real.exp_add,add_neg_cancel,Real.exp_zero] at hx
    linarith only [hx,mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hq.le)]
  by_contra! hf
  obtain ⟨u,hw⟩ := odd_bound hb (show (cube L).Valid from ⟨hL,hL,hL⟩) (Real.exp_pos _).le hq hf
  linarith only [h L hL β _ hb hq u hw,hk,mul_le_mul_of_nonneg_left he hb.le,sq_pos_of_pos h₀]

theorem quadratic_gap :
    ∃ K : ℝ, 1 ≤ K ∧ ∀ L : ℕ, 3 ≤ L → ∀ β : ℝ, ∀ hb : 0 < β,
      ∀ r : ℝ, 0 < r → r ≤ 1 → K * (L:ℝ)^2 ≤ β*r →
      0 < ((torusData β hb).spectrum (cube L)).gap ∧
        ((torusData β hb).spectrum (cube L)).gap < (r:EReal) := by
  obtain ⟨K,hk,h⟩ := quadratic_ratio
  exact ⟨K,hk,fun L hL β hb r hr hu hx =>
    gap_of_ratio ⟨hL,hL,hL⟩ hb (h L hL β hb r hr hu hx)⟩

theorem pressure_cubic :
    ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ, 3 ≤ n → ∀ β : ℝ, C * (n:ℝ)^3 ≤ β →
      Real.log (1+1/22) < pressure n β := by
  obtain ⟨K,hk,h⟩ := quadratic_ratio
  have hp : 0 < K := by linarith
  refine ⟨4*K,by positivity,?_⟩
  intro n hn β he
  have hn' : (3:ℝ) ≤ n := by exact_mod_cast hn
  have hn0 : (0:ℝ) < n := by linarith
  have hb : 0 < β := lt_of_lt_of_le (by positivity) he
  have hh := h (2*n) (by omega) β hb (1/n) (by positivity)
    ((div_le_iff₀ hn0).mpr (by linarith)) (by
      rw [← mul_div_assoc,mul_one,le_div_iff₀ hn0]
      push_cast
      linarith only [he])
  by_contra! hf
  have hu : ((torusData β hb).spectrum (cube (2*n))).thermal n ≤ 1/42 :=
    invert hn ((test_iff β hb hn (by norm_num : (0:ℝ) ≤ 1/22)).mp hf)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  exact (one_level hn hh).not_ge hu

theorem first_power :
    ∃ C : ℝ, 0 < C ∧ ∀ τ : ℕ → ℝ, firstTimes τ → ∀ k : ℕ, τ k < C * (size k : ℝ)^3 := by
  obtain ⟨C,hc,h⟩ := pressure_cubic
  refine ⟨C,hc,?_⟩
  intro τ ht k
  by_contra! hf
  have hu := h (size k) (le_trans (by decide : 3 ≤ 800) (sizes k).1) _ hf
  rw [(ht k).2.1] at hu
  exact hu.not_ge (Real.log_le_log (by norm_num : (0:ℝ) < 65/64)
    (by norm_num : (65/64:ℝ) ≤ 1+1/22))

#print axioms quadratic_ratio
#print axioms quadratic_gap
#print axioms pressure_cubic
#print axioms first_power
end
end GapChain.Thermal
