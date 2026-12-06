/-! Row 2262, Lemma E: cleared-denominator arithmetic only. Lean 4.36.0, Init only, plain decide. -/

/-- 1/(2 (99/100)^2) = 5000/9801. -/
theorem e_const : 2 * 99 * 99 * 5000 = 9801 * 100 * 100 := by decide
#print axioms e_const

/-- (5000/9801)(1/100) = 50/9801 < 1/196. -/
theorem e_W_bound : 5000 * 196 < 9801 * 100 := by decide
#print axioms e_W_bound

/-- theta_0 on the cube: (5000/9801)(1/800) < 1/1568. -/
theorem e_theta0 : 5000 * 1568 < 9801 * 800 := by decide
#print axioms e_theta0

/-- Row 2206 step: 70 (1/100)^2 = 7/1000. -/
theorem e_contract : 70 * 1000 = 7 * 100 * 100 := by decide
#print axioms e_contract

/-- theta_0 at 2D: (5000/9801)(7/8000) < 1/2000. -/
theorem e_theta0_2D : 5000 * 7 * 2000 < 9801 * 8000 := by decide
#print axioms e_theta0_2D

/-- Casimir ledger: 1/100 + 1/2000 = 21/2000. -/
theorem e_casimir : 2000 + 100 = 21 * 100 := by decide
#print axioms e_casimir

/-- Twist deficit: 8 (1/1568) = 1/196. -/
theorem e_twist : 8 * 196 = 1568 := by decide
#print axioms e_twist
