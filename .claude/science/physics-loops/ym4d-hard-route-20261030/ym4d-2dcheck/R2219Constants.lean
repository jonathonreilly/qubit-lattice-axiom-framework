/-
Row 2219: exact constants used in the check of the rectangular doubling criterion
(OpenAI, O(3) continuum paper, Proposition 8.3, p. 71; same as [O(4) sharp mass] Proposition 2.2, p. 11).
Delta is scaled by 2^10: Delta = d / 1024 with d <= 1 at the threshold.
-/

-- Every use of Lemma 8.2 needs its argument <= 1/4; the largest argument is 3 * 2^(-10).
-- 3/1024 < 1/4  <=>  3 * 4 < 1024
theorem lemma82_premise : 3 * 4 < 1024 := by decide

-- 2*Delta + 4*Delta^2 <= 3*Delta  <=>  4*Delta <= 1 ; at Delta = 2^(-10): 4 <= 1024
theorem q4n_step : 4 ≤ 1024 := by decide

-- Delta(2n,2w) <= 2*(4 Delta^2) + 4*(3 Delta)^2 = (8 + 36) Delta^2 = 44 Delta^2 <= 64 Delta^2
theorem fortyfour : 2 * 4 + 4 * 3 * 3 = 44 := by decide
theorem fortyfour_le : 44 ≤ 64 := by decide

-- smallness preserved: 64 * (2^(-10))^2 <= 2^(-10)  <=>  64 <= 1024
theorem preserved : 64 ≤ 1024 := by decide

-- 64 * 2^(-10) = 2^(-4)  <=>  64 * 16 = 1024
theorem sixtyfour_ratio : 64 * 16 = 1024 := by decide

-- induction step of the doubly exponential bound, in exponent form:
-- if 64 D_k <= x^(2^k) with x = 64 D_0, then 64 D_(k+1) <= (64 D_k)^2 <= x^(2^(k+1)).
theorem pow_double (x k : Nat) : (x ^ (2 ^ k)) ^ 2 = x ^ (2 ^ (k + 1)) := by
  rw [← Nat.pow_mul, Nat.pow_succ]

-- 2^(-4 * 2^k) <= 2^(-2^k): exponent comparison 2^k <= 4 * 2^k
theorem exp_cmp (k : Nat) : 2 ^ k ≤ 4 * 2 ^ k := by
  have h : 1 * 2 ^ k ≤ 4 * 2 ^ k := Nat.mul_le_mul_right _ (by decide)
  simpa using h

#print axioms lemma82_premise
#print axioms q4n_step
#print axioms fortyfour
#print axioms fortyfour_le
#print axioms preserved
#print axioms sixtyfour_ratio
#print axioms pow_double
#print axioms exp_cmp
