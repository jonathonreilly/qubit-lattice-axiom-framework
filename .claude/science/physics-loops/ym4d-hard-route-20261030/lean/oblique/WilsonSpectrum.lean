import WilsonDip

/-!
An abstract positive spectrum with intervals of missing scales.
Each mode is a geometric sequence with ratio strictly between
zero and one. No claim of realization by a Wilson law.
-/
noncomputable section
open StressCharge Finset Real
open scoped Classical
namespace ObliqueWilson.Wave.Spectrum

def active (i : ℕ) := ∃ s : ℕ, 4^s ≤ i ∧ i < 2*4^s

def term (j i : ℕ) : ℝ :=
  if active i then exp (-(j:ℝ)/R i^2) / R i^8 else 0

def data (j : ℕ) := ∑' i, term j i

theorem scale (a b : ℕ) : R (a+b) = R a * R b := pow_add _ _ _
theorem mono {a b : ℕ} (h : a ≤ b) : R a ≤ R b := pow_le_pow_right₀ (by norm_num) h
theorem unit (a : ℕ) : 1 ≤ R a := one_le_pow₀ (by norm_num)

theorem geometric (j i : ℕ) :
    term j i = term 0 i * exp (-1/R i^2)^j := by
  unfold term
  split
  · rw [← exp_nat_mul,show (j:ℝ)*(-1/R i^2) = -(j:ℝ)/R i^2 by ring]
    simp only [Nat.cast_zero,neg_zero,zero_div,exp_zero]
    ring
  · ring

theorem interior (i : ℕ) : 0 < exp (-1/R i^2) ∧ exp (-1/R i^2) < 1 := by
  have := R_pos i
  exact ⟨exp_pos _,exp_lt_one_iff.mpr (by exact div_neg_of_neg_of_pos (by norm_num) (by positivity))⟩

theorem nonneg (j i : ℕ) : 0 ≤ term j i := by
  have := R_pos i
  unfold term
  split <;> positivity

theorem term_le (j i : ℕ) : term j i ≤ 1 / R i ^ 8 := by
  have := R_pos i
  unfold term
  split
  · exact div_le_div_of_nonneg_right (exp_le_one_iff.mpr
      (div_nonpos_of_nonpos_of_nonneg (by simp) (by positivity))) (by positivity)
  · positivity

theorem half_sum (n : ℕ) : (∑ i ∈ range n, 1 / R i) ≤ 2 := by
  have e : (∑ i ∈ range n, 1 / R i) + 2 / R n = 2 := by
    induction n with
    | zero => norm_num [R]
    | succ n ih =>
      rw [sum_range_succ,R_succ,show 2/(2*R n) = 1/R n by ring]
      rw [add_assoc,← add_div,show (1:ℝ)+1 = 2 by norm_num]
      exact ih
  linarith only [e,div_pos (by norm_num : (0:ℝ)<2) (R_pos n)]

theorem converges (j : ℕ) : Summable (term j) := by
  refine summable_of_sum_range_le (nonneg j) (c := 2) ?_
  intro n
  refine le_trans (sum_le_sum fun i _ => (term_le _ _).trans ?_) (half_sum n)
  exact one_div_le_one_div_of_le (R_pos i) (le_self_pow₀ (unit i) (by decide))

theorem data_nn (j : ℕ) : 0 ≤ data j := tsum_nonneg (nonneg j)

theorem data_anti : Antitone data := by
  intro j k hjk
  apply (converges k).tsum_le_tsum _ (converges j)
  intro i
  rw [geometric k,geometric j]
  exact mul_le_mul_of_nonneg_left
    (pow_le_pow_of_le_one (interior i).1.le (interior i).2.le hjk) (nonneg 0 i)

theorem occupied (i : ℕ) (h : active i) : exp (-1) ≤ level data i := by
  have e := (converges (4^i)).le_tsum i (fun t _ => nonneg _ t)
  apply le_trans _ (mul_le_mul_of_nonneg_left e (pow_nonneg (R_pos i).le 8))
  have p := R_pos i
  rw [term,if_pos h,cast_steps,neg_div,div_self (by positivity : R i ^ 2 ≠ 0),
    mul_div_cancel₀ _ (by positivity : R i ^ 8 ≠ 0)]

theorem exp_bound {x : ℝ} (hx : 0 < x) : exp (-x) ≤ 3125 / x^5 := by
  rw [exp_neg,inv_le_iff_one_le_mul₀' (exp_pos _),← mul_div_assoc,le_div_iff₀ (by positivity)]
  have a : x / 5 ≤ exp (x / 5) := by linarith only [add_one_le_exp (x/5)]
  have b := pow_le_pow_left₀ (by positivity : 0 ≤ x/5) a 5
  rw [← exp_nat_mul,show ((5:ℕ):ℝ)*(x/5) = x by norm_num; ring] at b
  linarith only [b]

theorem earlier (k i : ℕ) :
    R k^8 * term (4^k) i ≤ 3125 * (R i / R k)^2 := by
  have p := R_pos k
  have q := R_pos i
  unfold term
  split
  · rw [cast_steps,neg_div]
    have a := exp_bound (by positivity : 0 < R k^2 / R i^2)
    apply le_trans (mul_le_mul_of_nonneg_left
      (div_le_div_of_nonneg_right a (pow_nonneg q.le 8)) (pow_nonneg p.le 8))
    exact le_of_eq (by field_simp)
  · simp only [mul_zero]
    positivity

#print axioms geometric
#print axioms converges
#print axioms occupied
#print axioms earlier
end ObliqueWilson.Wave.Spectrum
