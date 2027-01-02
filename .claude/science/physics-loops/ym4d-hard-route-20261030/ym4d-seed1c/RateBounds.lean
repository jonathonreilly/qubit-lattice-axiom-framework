import Init

set_option autoImplicit false

namespace Seed1c

-- Lean 4.36.0, ordinary kernel reduction. The statements check the
-- integer products for two Haar moments, the rational lower and upper
-- bounds at three couplings, and the two endpoint comparisons for the root.
-- The Haar integrals, Bessel inequalities and signed trace limit are
-- proved in the accompanying mathematical text.

def lowerNumerator (p q : Nat) : Nat := 30 * p * q
def lowerDenominator (p q : Nat) : Nat := 24 * q^2 + p^2
def upperNumerator (p q : Nat) : Nat := 5 * p * (48 * q^2 + p^2)
def upperDenominator (p q : Nat) : Nat := q * (192 * q^2 + 12 * p^2)

def evenMomentProducts (k : Nat) : Nat × Nat :=
  match k with
  | 0 => (1, 1)
  | j + 1 =>
    let previous : Nat × Nat := evenMomentProducts j
    ((2 * j + 1) * previous.1, (2 * j + 4) * previous.2)

theorem momentProducts :
    4 * (evenMomentProducts 1).1 = (evenMomentProducts 1).2 ∧
    512 * (evenMomentProducts 5).1 = 21 * (evenMomentProducts 5).2 := by decide

theorem sevenTenths :
    lowerNumerator 7 10 * 2449 = 2100 * lowerDenominator 7 10 ∧
    upperNumerator 7 10 * 39576 = 33943 * upperDenominator 7 10 ∧
    (33943 : Nat) < 39576 := by decide

theorem fourFifths :
    lowerNumerator 4 5 * 77 = 75 * lowerDenominator 4 5 ∧
    upperNumerator 4 5 * 39 = 38 * upperDenominator 4 5 ∧
    (38 : Nat) < 39 := by decide

theorem couplingOne :
    lowerNumerator 1 1 * 5 = 6 * lowerDenominator 1 1 ∧
    upperNumerator 1 1 * 204 = 245 * upperDenominator 1 1 ∧
    (5 : Nat) < 6 := by decide

theorem thresholdBracket :
    upperNumerator 411 500 < upperDenominator 411 500 ∧
    lowerDenominator 4113 5000 < lowerNumerator 4113 5000 := by decide

end Seed1c
