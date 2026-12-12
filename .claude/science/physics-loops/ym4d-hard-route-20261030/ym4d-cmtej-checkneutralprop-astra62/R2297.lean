/- Row 2297. Closed integer checks for the written comparisons and size choices.
   All comparisons of rationals have their denominators cleared. -/
namespace R2297

theorem sizes :
    (2 ^ 6 : Nat) = 64 ∧ 512 * 64 = 2 ^ 15 ∧ 4 ∣ (2 ^ 15 : Nat) ∧
    512 ^ 4 = (2 ^ 36 : Nat) ∧ 3 * 512 ≤ (2 ^ 70 : Nat) ∧
    4 ∣ (2 ^ 70 : Nat) ∧ 1500 * 7 = (10 * 1050 : Nat) := by decide
#print axioms sizes

/-- At x = 3/20 the quadratic Taylor majorant is 883/760. -/
theorem exponential_rounding :
    (23 * 38 + 9 : Nat) = 883 ∧ 20 * 38 = (760 : Nat) ∧
    883 * 500 < (581 * 760 : Nat) := by decide
#print axioms exponential_rounding

/-- P1 away from an exact dyadic side costs a factor of five. -/
theorem pressure_rounded_side :
    5 * 2 ^ 36 * 7 ^ 64 * 20 ≤ (511 * 3 * 1050 * 10 ^ 64 : Nat) := by decide
#print axioms pressure_rounded_side

/-- Four one-axis log-purity bounds after zero, one, two and three enlargements. -/
theorem pressure_bridge :
    2 * (8 + 4 * 4 + 2 * 4 ^ 2 + 4 ^ 3) = (240 : Nat) ∧
    240 * 100 < (2 ^ 18 : Nat) ∧ 2 ^ 18 < (2 ^ 19 : Nat) ∧
    10203 * 9801 < (10000 * 10000 : Nat) ∧
    10000 * 10000 < (10204 * 9801 : Nat) := by decide
#print axioms pressure_bridge

theorem control_constants :
    (2 ^ 3 : Nat) = 8 ∧ 2 ^ 4 - 1 = (15 : Nat) ∧
    15 * 7 * 100 > (8 : Nat) ∧ (2 * 4) * 2 < (512 : Nat) ∧
    3 ^ 4 * 50 < (9801 : Nat) ∧ 3 ^ 4 < (200 : Nat) ∧
    (3 * 3 : Nat) = 9 ∧ 2 * 4 = (8 : Nat) ∧ 8 < (9 : Nat) := by decide
#print axioms control_constants

theorem two_periods :
    2 * 3 > (4 : Nat) ∧ 2 * 256 = (512 : Nat) ∧
    3 ^ 256 * 2 ^ 19 < (4 ^ 256 : Nat) := by decide
#print axioms two_periods

end R2297
