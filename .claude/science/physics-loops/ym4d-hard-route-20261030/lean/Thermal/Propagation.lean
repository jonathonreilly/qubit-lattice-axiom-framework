import ShortSteps.Iterate

/-! From a single finite estimate to all large cubes, retaining its rate. -/

namespace GapChain.Thermal
open Filter ShortSteps
noncomputable section

def Below (B : BoxSpectrum) (r : ℝ) : Prop :=
  ∀ i, B.ratio i ≤ Real.exp (-r)

def HasSeedRate (T : TorusData) (r : ℝ) : Prop :=
  ∃ n : ℕ, 800 ≤ n ∧ 20164 * T.seed n ≤ Real.exp (-r*n)

theorem below_at {B : BoxSpectrum} {t : ℕ} (ht : 3 ≤ t) {r : ℝ}
    (hs : B.thermal t ≤ Real.exp (-r*t)) : Below B r := by
  intro i
  apply (pow_le_pow_iff_left₀ (B.nonneg i) (Real.exp_pos _).le (by omega : t ≠ 0)).mp
  rw [← Real.exp_nat_mul,mul_comm (t:ℝ)]
  exact (B.member_le ht i).trans hs

theorem extend_trace {B : BoxSpectrum} {t n : ℕ} (ht : 3 ≤ t) (hn : t ≤ n)
    {r : ℝ} (hb : Below B r) :
    B.thermal n ≤ B.thermal t * Real.exp (-r*((n:ℝ)-t)) := by
  have hc : Real.exp (-r*((n:ℝ)-t)) = Real.exp (-r)^(n-t) := by
    rw [← Real.exp_nat_mul,Nat.cast_sub hn,mul_comm]
  rw [hc]
  refine ((B.summable (ht.trans hn)).tsum_le_tsum ?_
    ((B.summable ht).mul_right (Real.exp (-r)^(n-t)))).trans_eq
    ((B.summable ht).hasSum.mul_right _).tsum_eq
  intro i
  change B.ratio i ^ n ≤ B.ratio i ^ t * Real.exp (-r)^(n-t)
  exact le_trans (by rw [← pow_add,Nat.add_sub_of_le hn] :
    B.ratio i ^ n ≤ B.ratio i ^ t * B.ratio i ^ (n-t))
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (B.nonneg i) (hb i) _)
      (pow_nonneg (B.nonneg i) t))

theorem propagate_rate {T : TorusData} {r : ℝ} (hr : 0 < r) (hf : HasSeedRate T r) :
    ∀ᶠ n in atTop, Below (T.spectrum (cube (2*n))) r ∧
      71 * T.seed n ≤ Real.exp (-r*n) := by
  obtain ⟨b,hb,hs⟩ := hf
  have hb' : 0 < b := by omega
  have hlt : Real.exp (-r*b) < 1 := Real.exp_lt_one_iff.mpr
    (mul_neg_of_neg_of_pos (by linarith) (by exact_mod_cast hb'))
  have hsmall : T.seed b < 1/5041 := by linarith
  filter_upwards [eventually_ge_atTop b] with n hn
  let k := Nat.log 2 (n / b)
  let t := 2^k*b
  have hx : n / b ≠ 0 := (Nat.div_pos hn hb').ne'
  have hlo : t ≤ n := (Nat.le_div_iff_mul_le hb').mp (Nat.pow_log_le_self 2 hx)
  have hhi : n < 2^(k+1) * b := (Nat.div_lt_iff_lt_mul hb').mp
    (Nat.lt_pow_succ_log_self (by decide : 1 < 2) (n/b))
  rw [pow_succ] at hhi
  have ht : 3 ≤ t := le_trans (by omega : 3 ≤ b) (Nat.le_mul_of_pos_left _ (by positivity))
  let B := T.spectrum (cube (2*n))
  have hmid : B.thermal t ≤ Real.exp (-r*t) / 71 := by
    refine (T.intermediate_thermal (by omega : 3 ≤ b) hsmall k (2*n)
      (by unfold t at hlo; omega) (by linarith)).trans ?_
    have he : Real.exp (-r*t) = Real.exp (-r*b)^(2^k) := by
      rw [← Real.exp_nat_mul]
      dsimp [t]
      push_cast
      congr 1
      ring
    rw [he]
    exact div_le_div_of_nonneg_right (pow_le_pow_left₀
      (by positivity [seed_nonneg T b]) (by linarith [seed_nonneg T b]) _) (by norm_num)
  have hB := below_at (r := r) ht (hmid.trans (by linarith [Real.exp_pos (-r*t)]))
  refine ⟨hB,?_⟩
  have h := (extend_trace ht hlo hB).trans
    (mul_le_mul_of_nonneg_right hmid (Real.exp_pos _).le)
  rw [div_mul_eq_mul_div,← Real.exp_add, show -r*t + -r*((n:ℝ)-t) = -r*n by ring] at h
  change 71 * B.thermal n ≤ _
  linarith

#print axioms below_at
#print axioms extend_trace
#print axioms propagate_rate
end
end GapChain.Thermal
