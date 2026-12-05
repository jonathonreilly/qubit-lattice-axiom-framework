import Init

set_option autoImplicit false

-- The kernel compares the two fixed-colour majorants after clearing denominators.
theorem cubeComparisons :
    (1 : Nat) * 3^12 < 81 * 516 * 2^12 ∧
    (1 : Nat) * 2^10 * 3^4 < 256 * 44 * 2^4 := by decide

-- For a nine-face plane, the Kraft replacement at area sixteen
-- gives a strictly smaller price at both of the specified couplings.
-- The two values of five times x are 7/10 and 29/40.
theorem nineFaceKraftRatios :
    (7 : Nat)^16 < 7^9 * 10^7 ∧
    (29 : Nat)^16 < 29^9 * 40^7 := by decide

-- After division by x^9 and multiplication by 1000^7, this is the
-- comparison of the four terms left above 4*x^6 against x^9 at x=1/1000.
theorem missedPlane :
    (60 : Nat) * 1000^6 + 80 * 1000^4 + 1092 * 1000^2 + 5^15 < 1000^7 := by decide

#print axioms cubeComparisons
#print axioms nineFaceKraftRatios
#print axioms missedPlane
