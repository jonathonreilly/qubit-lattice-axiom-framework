import Physical

namespace GapChain.ShortSteps
noncomputable section

/-- The last size on the ladder at or below the physical length
divided by B. This definition does not involve the pressure. -/
def straddles (B extent i : ℕ) : Prop :=
  B * size i ≤ extent ∧ extent < B * size (i+1)

theorem size_strict (k : ℕ) : size k < size (k+1) := by
  have := sizes k
  omega

theorem straddle {B extent : ℕ} (hb : 0 < B) (he : B*size 0 ≤ extent) :
    ∃ i, straddles B extent i := by
  by_contra hn
  have bound (i : ℕ) : B * size i ≤ extent := by
    induction i with
    | zero => exact he
    | succ k ih =>
      exact le_of_not_gt fun h => hn ⟨k,ih,h⟩
  have hl (k : ℕ) : k < size k := by
    induction k with
    | zero => decide
    | succ k ih => exact lt_of_le_of_lt (Nat.succ_le_of_lt ih) (size_strict k)
  exact (hl extent).not_ge ((Nat.le_mul_of_pos_left _ hb).trans (bound extent))

theorem front_size {B extent i : ℕ} (hb : 0 < B) (hs : straddles B extent i) (r : ℕ) :
    size (i+r) ≤ 2^r * extent :=
  (size_shift i r).trans (Nat.mul_le_mul_left _ ((Nat.le_mul_of_pos_left _ hb).trans hs.1))

/-- Lower bound on the time spent crossing r more sizes, using just
the selected mean-value points. -/
def delay (σ : ℕ → ℝ) (i r : ℕ) :=
  ∑ k ∈ Finset.range r, (high-low) / slopeAt σ (i+k)

theorem delay_le {τ σ : ℕ → ℝ} (hs : windows τ σ) (i r : ℕ) :
    delay σ i r ≤ τ (i+r) - τ i := by
  unfold delay
  induction r with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ← Nat.add_assoc]
    linarith only [ih,(hs (i+k)).2.2.2.2.2]

theorem delay_lower {τ σ : ℕ → ℝ} (hs : windows τ σ) (i r : ℕ) {D : ℝ}
    (hd : 0 < D) (h : ∀ k < r, slopeAt σ (i+k) ≤ D) :
    (r:ℝ)*(3/1235)/D ≤ delay σ i r := by
  have he : (r:ℝ)*(3/1235)/D = ∑ _k ∈ Finset.range r, (3/1235:ℝ)/D := by
    rw [Finset.sum_const,Finset.card_range,nsmul_eq_mul,mul_div_assoc]
  rw [he]
  unfold delay
  apply Finset.sum_le_sum
  intro k hk
  exact (div_le_div_of_nonneg_right spread hd.le).trans
    (div_le_div_of_nonneg_left (by linarith [spread]) (hs _).2.2.2.2.1
      (h k (Finset.mem_range.mp hk)))

#print axioms size_strict
#print axioms straddle
#print axioms front_size
#print axioms delay_le
#print axioms delay_lower
end
end GapChain.ShortSteps
