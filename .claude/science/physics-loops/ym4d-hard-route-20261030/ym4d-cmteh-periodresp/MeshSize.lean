/-! Row 2250. Exact integer facts behind the October mesh-size bound.
  e > 1957/720 (Taylor partial sum, positive terms), 1957/720 > 2718/1000,
  2718^16 > 8860000 * 1000^16 (so e^16 > 8.86e6), and the 4D site count
  (4 * 8860000)^4 > 10^30. -/
theorem taylor_partial : 720 + 720 + 360 + 120 + 30 + 6 + 1 = 1957 := by decide
theorem e_lower : 1957 * 1000 > 2718 * 720 := by decide
theorem pow16 : 2718 ^ 16 > 8860000 * 1000 ^ 16 := by decide
theorem sites4 : (4 * 8860000) ^ 4 > 10 ^ 30 := by decide
#print axioms taylor_partial
#print axioms e_lower
#print axioms pow16
#print axioms sites4
