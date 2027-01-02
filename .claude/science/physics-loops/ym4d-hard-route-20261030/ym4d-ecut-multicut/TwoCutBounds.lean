import Init

set_option autoImplicit false

namespace TwoCutBounds

-- Lean 4.36.0. On replay, the kernel checks the closed Nat statements below
-- by reduction with decide. They are the cleared comparisons for the Bessel
-- floor, the vacuum series, the fusion odds, the two thresholds, and the
-- reflected middle cut. The group integrals and infinite sums have hand proofs.

theorem besselAndVacuum :
    15 * 16 > 3 * (77 : Nat) ∧
    2 * 4 < (5 : Nat) ^ 6 := by
  decide

theorem fusionRatio :
    (125 : Nat) * 128 * 129 ^ 2 = 16 * 16641000 := by
  decide

theorem fundamentalOdds :
    (2 : Nat) * 3 ^ 9 * 125 * 128 ^ 3 * 262144 =
      2460375 * 16 ^ 10 ∧
    2460375 > 9 * (262144 : Nat) := by
  decide

theorem erasureAndTreeThresholds :
    (100 : Nat) ^ 6 < 101 ^ 6 ∧
    7000 * 4 * (9 : Nat) ^ 6 < 50 ^ 6 ∧
    4 * (9 : Nat) ^ 6 * 3906250000 = 531441 * 50 ^ 6 := by
  decide

theorem middleCutMargins :
    (16641000 : Nat) > 6 ^ 5 ∧
    3 * (6 : Nat) > 16 ∧
    (6 : Nat) ^ 4 > 99 ∧
    99 * (200 : Nat) > 31 * 600 := by
  decide

end TwoCutBounds
