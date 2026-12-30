import Iterate

namespace GapChain.ShortSteps
noncomputable section

/-- For the first few steps the period may be too short to round up
to six fifths. Use an exact doubling and a smaller starting value. -/
theorem twiceSide (T : TorusData) (R : Box) (hv : R.Valid) (i : Axis)
    {n L : ℕ} (hn : 3 ≤ n) (hlo : 2*n ≤ L) (hhi : L ≤ 4*n) {y : ℝ}
    (hy : (T.spectrum (R.replace i (2*n))).thermal n ≤ y) (hs : y ≤ 3/100) :
    (T.spectrum (R.replace i L)).thermal n ≤ 2.11*y := by
  let B := T.spectrum (R.replace i L)
  have hy₀ : 0 ≤ y := ((T.spectrum (R.replace i (2*n))).thermal_nonneg n).trans hy
  have hp : passes B n ((1+y)^4-1) := by
    have hl := cross T R hv i hn hlo
    have hh := hl.trans (mul_le_mul_of_nonneg_left
      (Real.log_le_log (by linarith [(T.spectrum (R.replace i (2*n))).thermal_nonneg n])
        (add_le_add_right hy 1)) (Nat.cast_nonneg _))
    unfold passes
    rw [add_comm (1:ℝ), sub_add_cancel]
    apply (Real.log_le_log_iff (pow_pos (B.weight_pos n) 2)
      (mul_pos (by positivity) (B.weight_pos _))).mp
    rw [Real.log_pow, Real.log_mul (by positivity) (B.weight_pos _).ne', Real.log_pow]
    push_cast
    have hn' : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
    apply le_of_mul_le_mul_left _ hn'
    change (n:ℝ) * (2 * Real.log (B.weight n) - Real.log (B.weight (2*n))) ≤ _ at hh
    have hl' : (L:ℝ) ≤ 4*n := by exact_mod_cast hhi
    linarith only [hh, mul_le_mul_of_nonneg_right hl' (Real.log_nonneg (by linarith : 1 ≤ 1+y))]
  apply invert hn hp (sub_nonneg.mpr (one_le_pow₀ (by linarith))) (by positivity) (by linarith)
  have hpoly : (1+y)^4-1 = y*(4+6*y+4*y^2+y^3) := by ring
  rw [hpoly, mul_assoc]
  have hl : (4+6*y+4*y^2+y^3) * (1+(2.11*y)^2) ≤
      (4+6*(3/100:ℝ)+4*(3/100)^2+(3/100)^3) * (1+(2.11*(3/100))^2) := by gcongr
  linarith only [mul_le_mul_of_nonneg_left hl hy₀, hy₀]

theorem midSide (T : TorusData) {n L : ℕ} (hn : 3 ≤ n)
    (hy : T.seed n ≤ 1/150) (hlo : 2*n ≤ L) (hhi : L ≤ 4*n) :
    (T.spectrum (cube L)).thermal n ≤ 2.11*(2.11*(2.11*T.seed n)) := by
  have hb : 3 ≤ 2*n := by omega
  have hw : 3 ≤ L := by omega
  let R₁ : Box := ⟨L,2*n,2*n⟩
  let R₂ : Box := ⟨L,L,2*n⟩
  have hx : (T.spectrum R₁).thermal n ≤ 2.11*T.seed n :=
    twiceSide T (cube (2*n)) ⟨hb,hb,hb⟩ .x hn hlo hhi le_rfl (by linarith)
  have h2 : (T.spectrum R₂).thermal n ≤ 2.11*(2.11*T.seed n) :=
    twiceSide T R₁ ⟨hw,hb,hb⟩ .y hn hlo hhi hx (by linarith)
  have h3 : (T.spectrum (cube (L))).thermal n ≤ 2.11*(2.11*(2.11*T.seed n)) :=
    twiceSide T R₂ ⟨hw,hw,hb⟩ .z hn hlo hhi h2 (by linarith)
  exact h3

theorem twice (T : TorusData) {n : ℕ} (hn : 3 ≤ n)
    (hy : T.seed n ≤ 1/150) : 90*T.seed (2*n) ≤ (90*T.seed n)^2 := by
  have h3 := midSide T hn hy (by omega : 2*n ≤ 4*n) le_rfl
  let B := T.spectrum (cube (4*n))
  have ht := B.thermal_add hn hn
  change 90*(T.spectrum (cube (2*(2*n)))).thermal (2*n) ≤ _
  rw [show 2*(2*n) = 4*n by omega, two_mul]
  have hh := pow_le_pow_left₀ (B.thermal_nonneg n) h3 2
  change 90*B.thermal (n+n) ≤ _
  nlinarith only [ht, hh, sq_nonneg (T.seed n)]


theorem powers (T : TorusData) {n : ℕ} (hn : 3 ≤ n)
    (hy : T.seed n ≤ 1/150) (k : ℕ) :
    90*T.seed (2^k*n) ≤ (3/5:ℝ)^(2^k) := by
  induction k with
  | zero => simpa using (show 90*T.seed n ≤ (3/5:ℝ) by linarith)
  | succ k ih =>
    have ha : 3 ≤ 2^k*n := hn.trans (Nat.le_mul_of_pos_left _ (by positivity))
    have hle : (3/5:ℝ)^(2^k) ≤ 3/5 := by
      simpa using pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 3/5)
        (by norm_num) (show 1 ≤ 2^k from Nat.succ_le_of_lt (by positivity))
    rw [show 2^(k+1)*n = 2*(2^k*n) by ring]
    refine (twice T ha (by linarith)).trans ?_
    rw [pow_succ 2 k, pow_mul]
    exact pow_le_pow_left₀ (by positivity [seed_nonneg T (2^k*n)]) ih _

/-- A volume-independent bound in lattice units. Every integer
spatial length from 2n onward is included. -/
theorem lattice (T : TorusData) {n L : ℕ} (hn : 3 ≤ n)
    (hy : T.seed n ≤ 1/150) (h : 2*n ≤ L) :
    ((Real.log (5/3) / n : ℝ) : EReal) ≤ (T.spectrum (cube L)).gap := by
  have hbase : (0 : ℝ) < 2*n := by
    have hn' : 0 < n := by omega
    positivity
  obtain ⟨k,hk₁,hk₂⟩ := exists_nat_pow_near
    ((one_le_div hbase).2 (show (2:ℝ)*n ≤ L by exact_mod_cast h))
    (by norm_num : (1:ℝ) < 2)
  have hlo : 2*(2^k*n) ≤ L := by
    exact_mod_cast (show (2:ℝ)*(2^k*n) ≤ L by linarith only [(le_div_iff₀ hbase).1 hk₁])
  have hhi : L ≤ 4*(2^k*n) := by
    rw [pow_succ] at hk₂
    exact_mod_cast (show (L:ℝ) ≤ 4*(2^k*n) by linarith only [(div_lt_iff₀ hbase).1 hk₂])
  let B := T.spectrum (cube L)
  have hpow := powers T hn hy k
  have hk : (3/5:ℝ)^(2^k) ≤ 3/5 := by
    simpa using pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 3/5)
      (by norm_num) (show 1 ≤ 2^k from Nat.succ_le_of_lt (by positivity))
  have ha : 3 ≤ 2^k*n := hn.trans (Nat.le_mul_of_pos_left _ (by positivity))
  have hb := midSide T ha (by linarith) hlo hhi
  have hr (i : ℕ) : B.ratio i ^ n ≤ 3/5 := by
    have hp := (B.member_le ha i).trans hb
    apply (pow_le_pow_iff_left₀ (pow_nonneg (B.nonneg i) n)
      (by norm_num) (by positivity : (2:ℕ)^k ≠ 0)).mp
    rw [← pow_mul, Nat.mul_comm n]
    linarith only [hp, hpow, seed_nonneg T (2^k*n)]
  have hg := B.gap_of_pow_bound (by omega : 0 < n) hr
  rw [if_neg (by norm_num : (3/5:ℝ) ≠ 0), show 1/(3/5:ℝ) = 5/3 by norm_num] at hg
  exact hg

#print axioms twiceSide
#print axioms midSide
#print axioms twice
#print axioms powers
#print axioms lattice
end
end GapChain.ShortSteps
