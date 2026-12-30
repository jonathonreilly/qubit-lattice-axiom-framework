import WilsonSpectralHole

/-!
Strict separation for a single moment sequence of a positive
discrete measure on (0,1). Both tests have reference one here.
-/
noncomputable section
open StressCharge Finset Real Filter
namespace ObliqueWilson.Wave.Spectrum

theorem old_lower (m : ℕ) (h : 2 ≤ m) :
    m * exp (-1) ≤ 32 * fourthCost data m := by
  have nn (i) : 0 ≤ level data i :=
    mul_nonneg (pow_nonneg (R_pos i).le _) (data_nn _)
  have t (l : ℕ) : ∑ i ∈ range (l+1), level data i ≤ 4 * fourthCost data l := by
    induction l with
    | zero =>
      norm_num [fourthCost,count,level,R]
      linarith only [data_nn 0,data_anti (show 0 ≤ 1 by decide)]
    | succ l ih =>
      rw [sum_range_succ]
      linarith only [ih,fourth_increase data data_anti l,nn (l+1)]
  let s := Nat.log 4 (m/2)
  let a := 4^s
  have small : a ≤ m/2 := Nat.pow_log_le_self 4 (by omega)
  have big : m/2 < 4*a := by
    have b := Nat.lt_pow_succ_log_self (by decide : 1 < 4) (m/2)
    rw [pow_succ'] at b
    exact b
  have low : (∑ _i ∈ Ico a (2*a), exp (-1)) ≤ ∑ i ∈ range (m+1), level data i := by
    refine le_trans (b := ∑ i ∈ Ico a (2*a), level data i) ?_ ?_
    · exact sum_le_sum fun i hi => occupied i ⟨s,mem_Ico.mp hi⟩
    · apply sum_le_sum_of_subset_of_nonneg _ (fun i _ _ => nn i)
      intro i hi
      exact mem_range.mpr (by have := mem_Ico.mp hi; omega)
  rw [sum_const,Nat.card_Ico,nsmul_eq_mul,show 2*a-a = a by omega] at low
  have le : (m:ℝ) ≤ 8*a := by exact_mod_cast (show m ≤ 8*a by omega)
  linarith only [t m,low,mul_le_mul_of_nonneg_right le (exp_pos (-1)).le]

theorem new_small (ε : ℝ) (ep : 0 < ε) :
    ∃ᶠ m in atTop, sampled data m ≤ ε * R m := by
  let B := max (data 0) 3127
  obtain ⟨d,δ,dp,delay⟩ := choose_delay B ep
  obtain ⟨q,hq⟩ := pow_unbounded_of_one_lt (3127/δ) (by norm_num : (1:ℝ)<2)
  rw [frequently_atTop]
  intro N
  obtain ⟨s,big⟩ := pow_unbounded_of_one_lt (max N q) (by decide : (1:ℕ)<4)
  let a := 4^s
  have h : q ≤ a := (le_max_right _ _).trans big.le
  have k : N ≤ a := (le_max_left _ _).trans big.le
  have p : level data (3*a) ≤ δ * 1 := by
    rw [mul_one]
    refine (across (middle s)).trans ((div_le_iff₀ (R_pos _)).mpr ?_)
    rw [mul_comm]
    exact (div_le_iff₀ dp).mp (hq.le.trans (mono h))
  have b : quotientAt data (3*a) ≤ B*1 := by
    rw [mul_one]
    exact bounded_prefix data (le_max_left _ _) (fun i _ => (uniform i).trans (le_max_right _ _))
  have z := shift_bound data data_nn data_anti zero_le_one delay b p
  rw [mul_one,quotientAt,div_le_iff₀ (R_pos _)] at z
  exact ⟨3*a+d,by omega,z⟩

theorem strict :
    (∀ ε : ℝ, 0 < ε → ∃ᶠ m in atTop, sampled data m ≤ ε * R m) ∧
    ¬(∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, fourthCost data m ≤ ε * m) := by
  refine ⟨new_small,?_⟩
  intro good
  obtain ⟨m,sm,hm⟩ := ((good (exp (-1)/64) (by positivity)).and_eventually
    (eventually_ge_atTop 2)).exists
  have p : 0 < (m:ℝ) := by exact_mod_cast (show 0 < m by omega)
  linarith only [sm,old_lower m hm,mul_pos p (exp_pos (-1))]

#print axioms old_lower
#print axioms new_small
#print axioms strict
end ObliqueWilson.Wave.Spectrum
