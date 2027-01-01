import PrepareDips

/-! A scalar check on the gain needed at the eighth power.
This sequence of numbers makes no assertion of Wilson realization. -/
noncomputable section
open Filter Topology StressCharge
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint

def slowGain (j : ℕ) : ℝ := 1 / ((j:ℝ)+1)

theorem slow_success :
    (∀ j, 0 < slowGain j ∧ slowGain j ≤ 1) ∧
    ∀ ε : ℝ, 0 < ε → ∀ᶠ j in atTop, slowGain j ≤ ε := by
  constructor
  · intro j
    unfold slowGain
    exact ⟨by positivity,div_le_self zero_le_one (by simp)⟩
  intro ε he
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_ge_atTop (1/ε))] with j hj
  rw [slowGain,div_le_iff₀ (by positivity)]
  linarith [(div_le_iff₀ he).mp hj]

theorem no_fixed_gain {q : ℕ} (hq : 0 < q) (C : ℝ) :
    ∀ᶠ j in atTop, C < R (j/q)^2 * slowGain j := by
  have grow : ∀ n : ℕ, (n:ℝ)+1 ≤ R n := by
    intro n
    induction n with
    | zero => simp [R]
    | succ n ih => rw [R_succ,Nat.cast_succ]; linarith [one n]
  obtain ⟨N,h⟩ := exists_nat_gt (max C 0 * q)
  filter_upwards [eventually_ge_atTop (N*q)] with j hj
  have u : N ≤ j/q := (Nat.le_div_iff_mul_le hq).mpr hj
  have y := h.trans_le (show (N:ℝ) ≤ (↑(j/q : ℕ):ℝ) by exact_mod_cast u)
  have t : (j:ℝ)+1 ≤ ((j/q:ℕ)+1:ℝ) * q := by
    exact_mod_cast (show j+1 ≤ (j/q+1)*q from Nat.succ_le_of_lt
      ((Nat.div_lt_iff_lt_mul hq).mp (Nat.lt_succ_self (j/q))))
  rw [slowGain,← mul_div_assoc,mul_one,lt_div_iff₀ (by positivity)]
  apply (mul_le_mul (le_max_left C 0) t (by positivity) (le_max_right _ _)).trans_lt
  rw [mul_left_comm]
  have e := grow (j/q)
  apply (mul_lt_mul_of_pos_left y (by positivity : 0 < (↑(j/q:ℕ):ℝ)+1)).trans_le
  rw [sq]
  exact mul_le_mul e ((le_add_of_nonneg_right zero_le_one).trans e)
    (by positivity) (R_pos _).le

#print axioms slow_success
#print axioms no_fixed_gain
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
