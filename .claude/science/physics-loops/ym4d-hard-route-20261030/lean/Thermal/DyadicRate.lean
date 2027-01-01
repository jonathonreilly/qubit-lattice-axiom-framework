import Thermal.LocalLimit
import ShortSteps.Double

/-! Keep the base of the initial power through every doubling. -/

namespace GapChain.Thermal
open Filter ShortSteps
noncomputable section
variable {T : TorusData} {n : ℕ} {a : ℝ}

theorem dyadic_base (hn : 3 ≤ n) (hs : T.seed n ≤ 1/150) (ha : 90*T.seed n ≤ a^n)
    (k : ℕ) : 90*T.seed (2^k*n) ≤ a^(2^k*n) := by
  induction k with
  | zero => simpa using ha
  | succ k ih =>
    have ht : 3 ≤ 2^k*n := hn.trans (Nat.le_mul_of_pos_left _ (by positivity))
    have hh := powers T hn hs k
    have hu : (3/5:ℝ)^(2^k) ≤ 3/5 := by
      simpa using pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 3/5)
        (by norm_num) (show 1 ≤ 2^k from Nat.succ_le_of_lt (by positivity))
    rw [show 2^(k+1)*n = 2*(2^k*n) by ring]
    refine (twice T ht (by linarith)).trans ?_
    rw [Nat.mul_comm 2 (2^k*n),pow_mul]
    exact pow_le_pow_left₀ (by positivity [seed_nonneg T (2^k*n)]) ih _

theorem dyadic_gap (hn : 3 ≤ n) (hs : T.seed n ≤ 1/150) (hp : 0 < a)
    (ha : 90*T.seed n ≤ a^n) {L : ℕ} (hl : 2*n ≤ L) :
    ((-Real.log a : ℝ) : EReal) ≤ (T.spectrum (cube L)).gap := by
  have hbase : (0:ℝ) < 2*n := by
    have hn' : 0 < n := by omega
    positivity
  obtain ⟨k,hk₁,hk₂⟩ := exists_nat_pow_near
    ((one_le_div hbase).2 (show (2:ℝ)*n ≤ L by exact_mod_cast hl))
    (by norm_num : (1:ℝ) < 2)
  have hlo : 2*(2^k*n) ≤ L := by
    exact_mod_cast (show (2:ℝ)*(2^k*n) ≤ L by linarith only [(le_div_iff₀ hbase).1 hk₁])
  have hhi : L ≤ 4*(2^k*n) := by
    rw [pow_succ] at hk₂
    exact_mod_cast (show (L:ℝ) ≤ 4*(2^k*n) by linarith only [(div_lt_iff₀ hbase).1 hk₂])
  let B := T.spectrum (cube L)
  have ht : 3 ≤ 2^k*n := hn.trans (Nat.le_mul_of_pos_left _ (by positivity))
  have hx : (3/5:ℝ)^(2^k) ≤ 3/5 := by
    simpa using pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 3/5)
      (by norm_num) (show 1 ≤ 2^k from Nat.succ_le_of_lt (by positivity))
  have hb := midSide T ht (by linarith only [hx,powers T hn hs k]) hlo hhi
  have he (i : ℕ) : B.ratio i ^ 1 ≤ a := by
    rw [pow_one]
    apply (pow_le_pow_iff_left₀ (B.nonneg i) hp.le (by omega : 2^k*n ≠ 0)).mp
    exact ((B.member_le ht i).trans hb).trans (by
      linarith only [dyadic_base hn hs ha k,seed_nonneg T (2^k*n)])
  have hg := B.gap_of_pow_bound zero_lt_one he
  rw [if_neg hp.ne',one_div,Real.log_inv,Nat.cast_one,div_one] at hg
  exact hg

theorem dyadic_best (ht : BddAbove (rates T)) (hn : 3 ≤ n)
    (hs : T.seed n ≤ 1/150) (hp : 0 < a) (ha : 90*T.seed n ≤ a^n) :
    -Real.log a ≤ best T := by
  by_contra! hh
  have hz : 0 ≤ best T := le_csSup ht (show (0:ℝ) ∈ rates T from Or.inl rfl)
  obtain ⟨s,hs₁,hs₂⟩ := exists_between hh
  obtain ⟨N,hN⟩ := eventually_atTop.mp (factor hs₂)
  obtain ⟨k,hk⟩ : ∃ k : ℕ, N+800 ≤ 2^k := ⟨N+800,Nat.lt_two_pow_self.le⟩
  have hk' : N+800 ≤ 2^k*n := hk.trans (Nat.le_mul_of_pos_right _ (by omega))
  have hy := hN (2^k*n) (by omega)
  rw [neg_neg,mul_comm (Real.log _),Real.exp_nat_mul,Real.exp_log hp] at hy
  have hs' : HasSeedRate T s := by
    refine ⟨2^k*n,by omega,?_⟩
    linarith only [hy,dyadic_base hn hs ha k,seed_nonneg T (2^k*n)]
  exact hs₁.not_ge (le_csSup ht (show s ∈ rates T from Or.inr ⟨hz.trans_lt hs₁,hs'⟩))

#print axioms dyadic_base
#print axioms dyadic_gap
#print axioms dyadic_best
end
end GapChain.Thermal
