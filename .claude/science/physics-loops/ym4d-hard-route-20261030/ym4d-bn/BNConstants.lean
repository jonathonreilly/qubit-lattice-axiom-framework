import Init

/-!
Closed natural-number checks for the hand inequalities in FINISH row 1994.
Run with Lean 4.36.0: lean ym4d-bn/BNConstants.lean
Each declaration uses kernel reduction on natural numbers, via decide.
The analytic integration identities are proved in the accompanying note.
-/

namespace YM4DBN

theorem coupling_in_window :
    1011 * 50 < 51 * 1000 ∧ 51 * 20 ≤ 21 * 50 := by decide

-- The two endpoint stars have five other links each.
theorem rotation_costs :
    10 * 3 * 24 = 5 * 36 * 4 ∧
    2 * 7 * 3 * 24 = 7 * 36 * 4 := by decide

-- 1/12 + (4/9)(5/24) = 19/108.
-- The residual coefficient (1/81)(7/24)(12 beta) = 7 beta / 162.
theorem zero_field_coefficients :
    18 + 4 * 5 = 2 * 19 ∧
    7 * 12 * 162 = 7 * 81 * 24 := by decide

theorem zero_field_budget :
    30 * 19 + 7 * 21 = 3 * 239 ∧
    239 * 9 < 2 * 1080 ∧
    4 * 21^2 * 2 * 50 = 49 * 20^2 * 9 ∧ 49 < 50 := by decide

theorem bound_at_chosen_coupling :
    75 * 19 + 7 * 51 = 162 * 11 ∧
    11 * 51^2 < 50 * 25^2 := by decide

-- Oriented internal bonds per vertex in the open square.
theorem square_counts :
    2 * (4 * 3 + 3 * 4) = 3 * (4 * 4) ∧
    25 + 3 * 6 = 43 ∧ 25 + 4 * 6 = 49 := by decide

theorem conditional_budget :
    101 * 1000 < 1011 * 100 ∧
    43 * 101 * 15 > 26 * 25 * 100 ∧
    26^2 > 3 * 15^2 ∧
    43^2 = 1849 ∧ 49^2 = 2401 ∧ 12 * 25^2 = 7500 := by decide

-- The comparison at total field strength at most 1/1000.
theorem forest_budget :
    8 * 12 < 10^2 ∧ 2 * 36^2 < 9 * 17^2 ∧
    96 * 5 * 500 < 499^2 ∧
    8 * 17 + 3 = 139 ∧
    500 * 139 * 51 < 499 * 288 * 25 := by decide

end YM4DBN
