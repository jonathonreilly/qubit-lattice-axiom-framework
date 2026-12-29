import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

theorem cross_power {a q : ℝ} (ha : 0 ≤ a) (hu : a < 1) (hq : 0 < q) (hv : q < 1) :
    ∃ n : ℕ, a^n ≤ q ∧ q - a^n ≤ 1-a := by
  have hx : ∃ n : ℕ, a^n ≤ q :=
    ((tendsto_pow_atTop_nhds_zero_of_lt_one ha hu).eventually_le_const hq).exists
  let n := Nat.find hx
  have hn : a^n ≤ q := Nat.find_spec hx
  have hp : n ≠ 0 := fun he => hv.not_ge (by simpa [he] using hn)
  obtain ⟨k,hk⟩ := Nat.exists_eq_succ_of_ne_zero hp
  have hl : q < a^k := lt_of_not_ge (Nat.find_min hx (show k < n by omega))
  refine ⟨n,hn,?_⟩
  rw [hk,pow_succ]
  linarith only [hl,mul_nonneg (sub_nonneg.mpr (pow_le_one₀ ha hu.le (n := k))) (sub_nonneg.mpr hu.le)]

theorem power_spread {a b u : ℝ} (ha : a^2 ≤ 1) (hb : 0 ≤ b) (hv : b ≤ 1)
    (hu : 0 ≤ u) (he : b - a^2 ≤ (1-a^2)*u) (n : ℕ) :
    b^n ≤ (a^n)^2 + u := by
  induction n with
  | zero => simpa using hu
  | succ n ih =>
    rw [pow_succ b,pow_succ a,mul_pow]
    have h := mul_le_mul_of_nonneg_right he (pow_nonneg hb n)
    have hh := mul_le_mul_of_nonneg_right ih (sq_nonneg a)
    have hu' := mul_le_mul_of_nonneg_right (pow_le_one₀ hb hv (n := n))
      (show 0 ≤ (1-a^2)*u from mul_nonneg
        (sub_nonneg.mpr ha) hu)
    linarith only [h,hh,hu']

theorem drop_ratio {a b q c : ℝ} (ha : 0 ≤ a) (hu : a < 1) (hb : 0 ≤ b) (hv : b ≤ 1)
    (hc : 0 < c) (hq : 0 < q) (hq' : q < 1) (hlog : a^2 ≤ b)
    (hh : ∀ n : ℕ, c ≤ b^n - 2*q*a^n + q^2) :
    (c/2)*(1-a) ≤ 1 - 2*a + b := by
  by_contra! h
  have hd := sub_pos.mpr hu
  have hs : 1-a < c/2 := by
    apply lt_of_mul_lt_mul_right _ hd.le
    linarith only [hlog,h]
  have ht : (1-a)^2 < c/2 := by
    linarith only [hs,mul_nonneg ha hd.le]
  have he : b - a^2 ≤ (1-a^2)*(c/2) := by
    linarith only [h,sq_nonneg (1-a),mul_nonneg (mul_nonneg ha hd.le) hc.le]
  obtain ⟨n,hn,hdn⟩ := cross_power ha hu hq hq'
  have hp := power_spread (hlog.trans hv) hb hv (half_pos hc).le he n
  linarith only [hp,hh n,(pow_le_pow_left₀ (sub_nonneg.mpr hn) hdn 2).trans_lt ht]

#print axioms cross_power
#print axioms power_spread
#print axioms drop_ratio
end
end Phase
