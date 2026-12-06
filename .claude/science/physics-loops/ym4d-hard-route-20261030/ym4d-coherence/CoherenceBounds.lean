import Init

set_option autoImplicit false

namespace CoherenceBounds

-- Lean 4.36.0 replay specification. The kernel is asked to check only the
-- natural-number arithmetic in the five theorems below, using decide.
-- The corner graph, variational principle, Haar law, chessboard inequality,
-- mask integration, Taylor remainders and monotonicity are hand arguments.

private abbrev Fraction := Nat × Nat

private def less (a b : Fraction) : Bool :=
  decide (a.1 * b.2 < b.1 * a.2)

private def plus (a b : Fraction) : Fraction :=
  (a.1 * b.2 + b.1 * a.2, a.2 * b.2)

private def spinLower (t : Fraction) : Fraction :=
  let x : Nat := t.1 ^ 2
  let y : Nat := 4 * t.2 ^ 2
  (144 * y^3 + 72 * x * y^2 + 12 * x^2 * y + x^3, 144 * y^3)

private def spinUpper (t : Fraction) : Fraction :=
  plus (spinLower t) (50 * t.1^8, 49 * 2880 * (4 * t.2^2)^4)

private def expLower (t : Fraction) : Fraction :=
  let a : Nat := t.1
  let b : Nat := t.2
  (24 * b^4 + 24 * a * b^3 + 12 * a^2 * b^2 + 4 * a^3 * b + a^4, 24 * b^4)

private def expUpper (t : Fraction) : Fraction :=
  plus (expLower t) (20 * t.1^5, 19 * 120 * t.2^5)

-- The mass floor for a gauge-fixed corner, the tenth Haar moment,
-- and the Rayleigh lower bound from the constants in equation (1).
theorem cornerArithmetic :
    (512 : Nat) * 1 * 3 * 5 * 7 * 9 = 21 * 4 * 6 * 8 * 10 * 12 ∧
    (108 : Nat) + 2 = 81 + 29 ∧
    (13 : Nat) * (2 * 26 * 3 + 4 * (9 * 9 - 1)) * 2 = 68 * 26 * 7 ∧
    (68 : Nat) * 47 > 5 * 13 * 49 ∧
    (1630 : Nat) * 2 * 7 * 293^2 > 22 * 3 * 7^3 * 294^2 ∧
    (1600 : Nat) * 2 * 8 < 25 * 3 * 7^3 := by decide

-- The mass floor, the pressure floor at 7/10 and their block-scale comparison.
theorem registeredPrice :
    (1 : Nat) * 192 * 10^4 + 24 * 21^2 * 10^2 + 21^4 >
      33 * (192 * 10^4 / 20) ∧
    ((65 : Nat) * 100 + 24) * 20^2 < 33^2 * 2400 ∧
    (250 : Nat) * 35 * 36^2 = (250 - 61) * 12 * 25^2 * 8 ∧
    (6000 : Nat) + 4200 + 1470 + 343 > 12000 ∧
    (1296 : Nat) * 61 * 10 > 348 * 7 * 250 ∧
    (550 : Nat) * 3 * 49 * 24 = (550 - 109) * 4 * 100 * 11 ∧
    (1296 : Nat) * 109 * 10 > 348 * 7 * 550 := by decide

-- Four comparisons between the stated rational Taylor polynomials.
theorem cutoffPolynomials :
    less (spinUpper (147, 100)) (expLower (2591, 10000)) = true ∧
    less (expUpper (124, 1000)) (spinLower (126, 125)) = true ∧
    less (expUpper (269, 1000)) (spinLower (3, 2)) = true ∧
    less (spinUpper (36, 35)) (expLower (1295, 10000)) = true := by decide

-- Coarse exponential and logarithmic price comparisons for equation (8).
theorem allowanceArithmetic :
    (1095 : Nat) * 1000^7 < 2718^7 ∧
    (2719 : Nat)^7 < 1100 * 1000^7 ∧
    (1100 : Nat) * 142 < 1600 * 100 ∧ (1095 : Nat) * 149 > 1630 * 100 ∧
    (1095 : Nat) * 12 > 1296 * 10 ∧
    (1296 : Nat) * 157 + 7200 + 1000 < 29 * 7350 ∧
    (29 : Nat) * 74 * 25 < 4 * 1296 * 10 + 8 * 10 * 25 := by decide

-- Compare the pressure bounds in the two rows to the allowance interval.
theorem cutoffEndpoints :
    (2 : Nat) * 2591 * 12 < 157 * 10 * 12 + 35 * 124 * 10 ∧
    (2 : Nat) * 269 * 10 * 12 > 160 * 10 * 12 + 35 * 1295 := by decide

#print axioms cornerArithmetic
#print axioms registeredPrice
#print axioms cutoffPolynomials
#print axioms allowanceArithmetic
#print axioms cutoffEndpoints

end CoherenceBounds
