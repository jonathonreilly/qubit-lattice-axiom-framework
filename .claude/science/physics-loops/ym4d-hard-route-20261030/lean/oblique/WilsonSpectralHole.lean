import WilsonSpectrum

/-!
Estimate the normalized moments inside a missing block by summing
the modes on either side. The estimate also gives a uniform bound
when the width is zero.
-/
noncomputable section
open StressCharge Finset Real
namespace ObliqueWilson.Wave.Spectrum

def hole (k d : ℕ) := ∀ i, active i → i+d ≤ k ∨ k+d ≤ i

theorem middle (s : ℕ) : hole (3*4^s) (4^s) := by
  rintro i ⟨r,h,l⟩
  rcases le_or_gt r s with e|e
  · have := Nat.pow_le_pow_right (by decide : 0 < 4) e
    omega
  · have a : 4^(s+1) ≤ (4:ℕ)^r := Nat.pow_le_pow_right (by decide) e
    rw [pow_succ] at a
    omega

theorem left_tail {k d : ℕ} (gap : hole k d) (i : ℕ) (hi : i < k) :
    R k ^ 8 * term (4^k) i ≤ (3125 / R d) * (R i / R k) := by
  have p := R_pos k
  have q := R_pos i
  have t := R_pos d
  by_cases a : active i
  · have b : R i * R d ≤ R k := by
      rw [← scale]
      apply mono
      have := gap i a
      omega
    refine (earlier k i).trans ?_
    rw [pow_two,← mul_assoc]
    apply mul_le_mul_of_nonneg_right _ (by positivity)
    field_simp
    linarith only [b]
  · rw [term,if_neg a,mul_zero]
    positivity

theorem right_tail {k d : ℕ} (gap : hole k d) (j : ℕ) :
    R k ^ 8 * term (4^k) (k+j) ≤ (1/R d) * (1/R j) := by
  have p := R_pos k
  have q := R_pos j
  have t := R_pos d
  by_cases a : active (k+j)
  · have h := gap (k+j) a
    have dj : d ≤ j := by omega
    refine (mul_le_mul_of_nonneg_left (term_le _ _) (pow_nonneg p.le 8)).trans ?_
    rw [scale,show R k ^ 8 * (1 / (R k * R j) ^ 8) = (1/R j)^8 by field_simp]
    have le : 1/R j ≤ 1 := (div_le_one q).mpr (unit j)
    refine (pow_le_pow_of_le_one (by positivity : 0 ≤ 1/R j) le (by decide : 2 ≤ 8)).trans ?_
    rw [pow_two]
    exact mul_le_mul_of_nonneg_right (one_div_le_one_div_of_le t (mono dj)) (by positivity)
  · rw [term,if_neg a,mul_zero]
    positivity

theorem across {k d : ℕ} (gap : hole k d) : level data k ≤ 3127 / R d := by
  rw [level,data,← tsum_mul_left]
  let f := fun i => R k ^ 8 * term (4^k) i
  have nn (i) : 0 ≤ f i := mul_nonneg (pow_nonneg (R_pos k).le 8) (nonneg _ _)
  apply Real.tsum_le_of_sum_range_le nn
  intro n
  have r := R_pos k
  have p := R_pos d
  have a : (∑ i ∈ range k, f i) ≤ 3125/R d := by
    have b : (∑ i ∈ range k, R i / R k) ≤ 1 := by
      have c (m : ℕ) : ∑ i ∈ range m, R i ≤ R m := by
        induction m with
        | zero => simp [R]
        | succ m ih => rw [sum_range_succ,R_succ]; linarith only [ih]
      rw [← sum_div]
      exact (div_le_one r).mpr (c k)
    refine le_trans (sum_le_sum fun i hi => left_tail gap i (mem_range.mp hi)) ?_
    rw [← mul_sum]
    exact mul_le_of_le_one_right (by positivity) b
  have b : (∑ j ∈ range n, f (k+j)) ≤ (1/R d)*2 := by
    refine le_trans (sum_le_sum fun j _ => right_tail gap j) ?_
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (half_sum n) (by positivity)
  refine le_trans (b := ∑ i ∈ range (k+n), f i)
    (sum_le_sum_of_subset_of_nonneg (range_mono (by omega)) (fun i _ _ => nn i)) ?_
  rw [sum_range_add]
  exact (add_le_add a b).trans (le_of_eq (by ring))

theorem uniform (k : ℕ) : level data k ≤ 3127 := by
  have h : hole k 0 := fun i _ => by omega
  simpa [R] using across h

#print axioms middle
#print axioms across
#print axioms uniform
end ObliqueWilson.Wave.Spectrum
