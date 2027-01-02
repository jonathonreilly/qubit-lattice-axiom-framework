/-!
Row 2214. Cleared-denominator checks of the constants in the contraction (1)
of row 2080 and in the propagation bookkeeping of this row. Init only; kernel `decide`.
-/

/-- 288/527 ≤ 11/20 (single-axis constant c₀). -/
theorem c0_bound : 288 * 20 ≤ 11 * 527 := by decide
/-- 11/500 = (11/20)·8·(1/100)/2, and 500/489 < 41/40. -/
theorem denom_bound : 500 * 40 < 41 * 489 := by decide
theorem c0_half : 11 * 8 * 500 = 11 * 2 * 100 * 20 := by decide
/-- (41/40)·8/100 = 41/500 < 1/12. -/
theorem stay_in_range : 41 * 12 < 500 := by decide
/-- 66·(41/40)² < 70, with 66 = (11/20)·120 and 120 = 8+16+32+64. -/
theorem weights_sum : 8 * 1 + 4 * 4 + 2 * 16 + 1 * 64 = 120 ∧ 11 * 120 = 66 * 20 := by decide
theorem quad_const : 66 * 41 ^ 2 < 70 * 40 ^ 2 := by decide
/-- 70·16²/15 < 1200, and 1200/1600 = 3/4. -/
theorem coeff_1200 : 70 * 256 < 1200 * 15 ∧ 1200 * 4 = 3 * 1600 := by decide
/-- (7/10)^7 ≤ 7/80 and the (1a) convexity constants (17/10)³ ≤ 5, (17/7)³ ≤ 15. -/
theorem release_consts : 7 ^ 7 * 80 ≤ 7 * 10 ^ 7 ∧ 17 ^ 3 ≤ 5 * 10 ^ 3 ∧ 17 ^ 3 ≤ 15 * 7 ^ 3 := by
  decide
/-- Six dyadic doublings reach the CUB threshold at Q = 256:
(7/10)^64 / 1050 ≤ 255 / (81 · 2^32). -/
theorem six_doublings : 7 ^ 64 * (81 * 2 ^ 32) ≤ 255 * 1050 * 10 ^ 64 := by decide
/-- The same bound with five doublings does not reach it (bookkeeping only). -/
theorem five_doublings_short : 255 * 1050 * 10 ^ 32 < 7 ^ 32 * (81 * 2 ^ 32) := by decide
/-- Non-dyadic output side, k = 6: (16/(3·1600))·(7/10)^63 ≤ 255/(81·2^32). -/
theorem hoelder_six : 16 * 7 ^ 63 * (81 * 2 ^ 32) ≤ 3 * 1600 * 255 * 10 ^ 63 := by decide
/-- Purity margin: 1 + 3/10 + 9/200 + 9/1850 = 9989/7400 ≤ 625/457
(upper bound for e^{3/10} via n! ≥ 6·4^{n-3}). -/
theorem purity_surrogate : (7400 + 2220 + 333 + 36 = 9989) ∧ 9989 * 457 ≤ 625 * 7400 := by decide
/-- 27·(1/180)·2 = 3/10: Φ_Q ≤ (Q-1)/180 gives log(1+θ) ≤ 3/20 on cube 2Qn. -/
theorem purity_threshold : 27 * 2 * 10 = 3 * 180 := by decide

/-- Direct purity output at Q = 512 after six doublings:
2^36 · (7/10)^64 / 1050 ≤ 511 · 3/20. -/
theorem six_doublings_512 : 7 ^ 64 * 2 ^ 36 * 20 ≤ 3 * 511 * 1050 * 10 ^ 64 := by decide
/-- Five doublings do not reach it by this bound (bookkeeping only). -/
theorem five_doublings_512_short : 3 * 511 * 1050 * 10 ^ 32 < 7 ^ 32 * 2 ^ 36 * 20 := by decide
/-- Two release steps cover seven doublings for every admitted L ≥ 13: 13² ≥ 2^7. -/
theorem two_release_steps : 2 ^ 7 ≤ 13 ^ 2 := by decide

#print axioms c0_bound
#print axioms denom_bound
#print axioms c0_half
#print axioms stay_in_range
#print axioms weights_sum
#print axioms quad_const
#print axioms coeff_1200
#print axioms release_consts
#print axioms six_doublings
#print axioms five_doublings_short
#print axioms hoelder_six
#print axioms purity_surrogate
#print axioms purity_threshold
#print axioms six_doublings_512
#print axioms five_doublings_512_short
#print axioms two_release_steps
