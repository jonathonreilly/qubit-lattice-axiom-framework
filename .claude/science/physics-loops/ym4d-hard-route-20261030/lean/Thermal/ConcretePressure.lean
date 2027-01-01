import Thermal.ConcreteGap

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps
noncomputable section

theorem seed_of_ratio {n : ℕ} (hn : 3 ≤ n) {β : ℝ} (hb : 0 < β)
    (hh : ∃ i, Real.exp (-(4/(n:ℝ))) < ((torusData β hb).spectrum (cube (2*n))).ratio i) :
    1/55 < (torusData β hb).seed n := by
  have hn' : 0 < n := by omega
  have hn0 : (0:ℝ) < n := by exact_mod_cast hn'
  obtain ⟨i,hi⟩ := hh
  have he := pow_lt_pow_left₀ hi (Real.exp_pos _).le hn'.ne'
  rw [← Real.exp_nat_mul,show (n:ℝ) * -(4/(n:ℝ)) = -4 by field_simp,Real.exp_neg] at he
  have hp : Real.exp 4 ≤ 55 := by
    have hh := pow_le_pow_left₀ (Real.exp_pos 1).le
      (by linarith [Real.exp_one_lt_d9] : Real.exp 1 ≤ 2.72) 4
    rw [← Real.exp_nat_mul] at hh
    norm_num at hh
    linarith only [hh]
  have he' : 1/55 ≤ (Real.exp 4)⁻¹ := by
    rw [← one_div]
    exact one_div_le_one_div_of_le (Real.exp_pos _) hp
  exact (he'.trans_lt he).trans_le (((torusData β hb).spectrum (cube (2*n))).member_le hn i)

theorem pressure_of_ratio {n : ℕ} (hn : 3 ≤ n) {β : ℝ} (hb : 0 < β)
    (hh : ∃ i, Real.exp (-(4/(n:ℝ))) < ((torusData β hb).spectrum (cube (2*n))).ratio i) :
    high < pressure n β := by
  by_contra! hf
  unfold high at hf
  rw [show (65/64:ℝ) = 1+1/64 by norm_num, test_iff β hb hn (by norm_num)] at hf
  let B := (torusData β hb).spectrum (cube (2*n))
  have hu : B.thermal n ≤ 1/126 :=
    invert hn hf (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hl : 1/55 < B.thermal n := seed_of_ratio hn hb hh
  linarith only [hu,hl]

theorem concrete_pressure {n : ℕ} (hn : 3 ≤ n) {β : ℝ}
    (h : 576 * (n:ℝ)^2 * (n+4) ≤ β) : high < pressure n β := by
  have hn' : 0 < n := by omega
  have hn0 : (0:ℝ) < n := by exact_mod_cast hn'
  have hb : 0 < β := lt_of_lt_of_le (by positivity) h
  exact pressure_of_ratio hn hb (concrete_ratio (L := 2*n) (by omega) hb
    (by positivity : 0 < 4/(n:ℝ)) (by
      push_cast
      field_simp
      linarith only [h]))

theorem concrete_first {τ : ℕ → ℝ} (ht : firstTimes τ) (k : ℕ) :
    τ k < 576 * (size k : ℝ)^2 * (size k+4) := by
  by_contra! h
  have he := concrete_pressure (le_trans (by decide : 3 ≤ 800) (sizes k).1) h
  exact he.ne (ht k).2.1.symm

#print axioms seed_of_ratio
#print axioms pressure_of_ratio
#print axioms concrete_pressure
#print axioms concrete_first
end
end GapChain.Thermal
