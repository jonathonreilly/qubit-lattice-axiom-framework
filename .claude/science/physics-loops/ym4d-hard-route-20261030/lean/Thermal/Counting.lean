import Thermal.Propagation

/-! State counts on a grid of energies with spacing 1/t.
We quantify over finite selections to avoid choosing an ordering of the
eigenvalues. All estimates include multiplicity, with no contribution from
the zero slots. -/

namespace GapChain.Thermal
noncomputable section

def CountAt (B : BoxSpectrum) (t K : ℕ) (w : ℝ) : Prop :=
  ∀ k : ℕ, k < K → ∀ I : Finset ℕ, (∀ i ∈ I, Real.exp (-((k:ℝ)+1)) ≤ B.ratio i ^ t) →
    I.card * Real.exp (-(k:ℝ)) ≤ w

theorem count_of_trace (B : BoxSpectrum) {t K : ℕ} (ht : 3 ≤ t) :
    CountAt B t K (Real.exp 1 * B.thermal t) := by
  intro k _ I h
  have hh := Finset.sum_le_sum h
  rw [Finset.sum_const, nsmul_eq_mul] at hh
  have hf := (hh.trans ((B.summable ht).sum_le_tsum I
    (fun i _ => pow_nonneg (B.nonneg i) _)))
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hf (Real.exp_pos 1).le)
  rw [mul_left_comm, ← Real.exp_add, show 1 + -((k:ℝ)+1) = -(k:ℝ) by ring]

theorem grid_cover {x : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1) {t K : ℕ} (ht : 6 ≤ t) :
    x ^ t ≤ Real.exp (-(K:ℝ)/2) * x ^ 3 +
      ∑ k ∈ Finset.range K,
        if Real.exp (-((k:ℝ)+1)) ≤ x ^ t then Real.exp (-(k:ℝ)) else 0 := by
  have hn : ∀ k : ℕ, 0 ≤
      if Real.exp (-((k:ℝ)+1)) ≤ x ^ t then Real.exp (-(k:ℝ)) else 0 := by
    intro k
    split <;> positivity
  by_cases h : x ^ t ≤ Real.exp (-(K:ℝ))
  · apply le_add_of_le_of_nonneg _ (Finset.sum_nonneg (fun k _ => hn k))
    apply (sq_le_sq₀ (by positivity) (by positivity)).mp
    rw [mul_pow, ← Real.exp_nat_mul, show (↑(2:ℕ):ℝ) * (-(K:ℝ)/2) = -(K:ℝ) by
      push_cast; ring, ← pow_mul x 3 2, sq]
    exact mul_le_mul h (pow_le_pow_of_le_one hx hx' ht) (by positivity) (by positivity)
  have hp : 0 < x ^ t := (Real.exp_pos _).trans (lt_of_not_ge h)
  let y := -Real.log (x ^ t)
  have hy : 0 ≤ y := neg_nonneg.mpr
    (Real.log_nonpos hp.le (pow_le_one₀ hx hx'))
  have hK : y < K := by
    have := (Real.lt_log_iff_exp_lt hp).mpr (lt_of_not_ge h)
    unfold y
    linarith
  let j := ⌊y⌋₊
  have hj : j ∈ Finset.range K := Finset.mem_range.mpr ((Nat.floor_lt hy).mpr hK)
  refine le_add_of_nonneg_of_le (by positivity) (le_trans ?_
    (Finset.single_le_sum (fun k _ => hn k) hj))
  have h₁ : Real.exp (-((j:ℝ)+1)) ≤ x ^ t :=
    (Real.le_log_iff_exp_le hp).mp (by
      change -((↑⌊y⌋₊:ℝ) + 1) ≤ _
      linarith [Nat.lt_floor_add_one y,show y = -Real.log (x ^ t) from rfl])
  rw [if_pos h₁]
  exact (Real.log_le_iff_le_exp hp).mp (by
    change _ ≤ -(↑⌊y⌋₊:ℝ)
    linarith [Nat.floor_le hy,show y = -Real.log (x ^ t) from rfl])

theorem trace_of_count {B : BoxSpectrum} {t K : ℕ} {w : ℝ}
    (ht : 6 ≤ t) (hc : CountAt B t K w) :
    B.thermal t ≤ Real.exp (-(K:ℝ)/2) * B.thermal 3 + K*w := by
  apply (B.summable (by omega : 3 ≤ t)).tsum_le_of_sum_le
  intro I
  refine (Finset.sum_le_sum (fun i (_ : i ∈ I) =>
    grid_cover (K := K) (B.nonneg i) (B.le_one i) ht)).trans ?_
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_comm (s := I) (t := Finset.range K)]
  apply add_le_add
  · exact mul_le_mul_of_nonneg_left (B.atThree.sum_le_tsum I
      (fun i _ => pow_nonneg (B.nonneg i) _)) (by positivity)
  · have he : (K:ℝ)*w = ∑ _k ∈ Finset.range K, w := by simp
    rw [he]
    refine Finset.sum_le_sum ?_
    intro k hk
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
    exact hc k (Finset.mem_range.mp hk) _ (fun i hi => (Finset.mem_filter.mp hi).2)

#print axioms count_of_trace
#print axioms grid_cover
#print axioms trace_of_count
end
end GapChain.Thermal
