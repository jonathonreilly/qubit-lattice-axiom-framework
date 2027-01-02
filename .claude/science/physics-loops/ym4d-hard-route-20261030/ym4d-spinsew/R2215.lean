/-! Row 2215: exact arithmetic used in the first-law/second-law counterexample (section 7).
    Only Nat arithmetic, closed by `decide` (kernel Nat.ble/Nat.beq with GMP literals). -/

-- (a) Law 1 bad-set ceiling 19/4 is below the near-maximizer floor 6:  19 < 6*4.
theorem law1_gap : 19 < 6 * 4 := by decide
-- (b) cos(1/2) >= 1 - 1/8 = 7/8 and 8*(7/8) - 1 = 6 :  8*7 - 8 = 6*8.
theorem law1_floor : 8 * 7 - 8 = 6 * 8 := by decide
-- (c) x^3/6 - x^5/120 >= x^3/7 for x^2 <= 1  <=  1/6 - 1/7 = 1/42 >= 1/120 : 42 <= 120.
theorem cap_poly : 7 - 6 = 1 ∧ 42 ≤ 120 := by decide
-- (d) Law 1 cap constant: (1/6 - 1/120)/(2*(22/7)) = 133/5280 :  (20-1)*7*5280 = 133*120*2*22.
theorem law1_cap : (20 - 1) * 7 * 5280 = 133 * 120 * 2 * 22 := by decide
-- (e) Law 2 caps: deficit 40 bonds * 2 r^2 at r = 1/40 is 1/20:  80*20 = 1600 = 40*40.
theorem law2_deficit : 80 * 20 = 40 * 40 := by decide
-- (f) gap 1/8 - 1/20 = 3/40 :  5 - 2 = 3 over common denominator 40.
theorem law2_gap : 40 / 8 - 40 / 20 = 3 ∧ 40 % 8 = 0 ∧ 40 % 20 = 0 := by decide
-- (g) Law 2 cap constant: (1/20)^3/(7*2*(22/7)) = 1/352000 :  20^3 * 2 * 22 = 352000.
theorem law2_cap : 20 ^ 3 * 2 * 22 = 352000 := by decide
-- (h) e >= 2718/1000 from sum_{k<=6} 1/k! = 1957/720 :  1957*1000 >= 2718*720, and 1957 = 720*sum.
theorem e_partial : 720 + 720 + 360 + 120 + 30 + 6 + 1 = 1957 ∧ 2718 * 720 ≤ 1957 * 1000 := by decide
-- (i) Threshold: 2 * 352000^16 <= (2718/1000)^210, so e^{-3b/40} * 352000^16 <= 1/2 for b >= 2800.
theorem law2_threshold : 2 * 352000 ^ 16 * 1000 ^ 210 ≤ 2718 ^ 210 := by decide
-- (j) 3*2800/40 = 210.
theorem law2_b : 3 * 2800 = 210 * 40 := by decide

#print axioms law1_gap
#print axioms law1_floor
#print axioms cap_poly
#print axioms law1_cap
#print axioms law2_deficit
#print axioms law2_gap
#print axioms law2_cap
#print axioms e_partial
#print axioms law2_threshold
#print axioms law2_b
