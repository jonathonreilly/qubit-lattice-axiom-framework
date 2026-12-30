import Band

namespace GapChain.ShortSteps
noncomputable section

theorem size_bound (k : ℕ) : (size k : ℝ) ≤ 1536*(1201/1000:ℝ)^k := by
  induction k with
  | zero => simp [size]
  | succ k ih =>
    have h : 1000*(size (k+1) : ℝ) ≤ 1201*(size k : ℝ) := by
      exact_mod_cast (sizes k).2.2
    rw [pow_succ]
    linarith

theorem growth_exp : (1201/1000:ℝ) ≤ Real.exp 0.185 := by
  have h := Real.add_one_le_exp (0.185/16)
  have h' := pow_le_pow_left₀ (by norm_num) h 16
  rw [← Real.exp_nat_mul, show (↑(16:ℕ):ℝ)*(0.185/16) = 0.185 by norm_num] at h'
  exact le_trans (by norm_num) h'

theorem calibration_bound : 11 / (3*Real.pi^2) < (0.38:ℝ) := by
  rw [div_lt_iff₀ (by positivity)]
  nlinarith [Real.pi_gt_d2]

/-- The first ceil(14 β) steps fit in a fixed physical size for every
sufficiently late member of the calibrated sequence. -/
theorem steps_fit {L K : ℕ} (hL : 0 < L) {β : ℝ} (hβ : 0 < β)
    (hb : β ≤ 0.38*((K:ℝ)*Real.log L)) :
    size ⌈14*β⌉₊ ≤ 1920*L^K := by
  let k := ⌈14*β⌉₊
  have hk : (k:ℝ) < 14*β + 1 := Nat.ceil_lt_add_one (by positivity)
  have h₂ : (k:ℝ)*0.185 ≤ 0.185 + K*Real.log L := by linarith
  have h₀ : Real.exp 0.185 ≤ 5/4 :=
    (Real.exp_bound_div_one_sub_of_interval (by norm_num) (by norm_num)).trans (by norm_num)
  have hp : (0:ℝ) < L := by exact_mod_cast hL
  have upper : (size k:ℝ) ≤ 1920*(L:ℝ)^K := calc
    _ ≤ 1536*(1201/1000:ℝ)^k := size_bound _
    _ ≤ 1536*(Real.exp 0.185)^k := by gcongr; exact growth_exp
    _ = 1536*Real.exp (k*0.185) := by rw [Real.exp_nat_mul]
    _ ≤ 1536*Real.exp (0.185 + K*Real.log L) :=
      mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr h₂) (by norm_num)
    _ = 1536*(Real.exp 0.185 * (L:ℝ)^K) := by
      rw [Real.exp_add,Real.exp_nat_mul,Real.exp_log hp]
    _ ≤ _ := by linarith only [mul_le_mul_of_nonneg_right h₀ (pow_nonneg hp.le K)]
  exact_mod_cast upper

#print axioms size_bound
#print axioms growth_exp
#print axioms calibration_bound
#print axioms steps_fit
end
end GapChain.ShortSteps
