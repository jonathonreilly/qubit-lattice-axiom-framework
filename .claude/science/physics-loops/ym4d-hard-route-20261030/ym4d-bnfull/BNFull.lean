import Init

/-!
Optional arithmetic replay for FINISH row 1999 on Lean 4.36.0.
All statements are closed natural-number comparisons. No computed
estimate of a Wilson expectation or spectral gap enters these checks.
-/

namespace YM4DBNFull

theorem window_and_response_budget :
    1011 * 50 < 51 * 1000 ∧ 51 * 100 < 119 * 50 ∧
    11 * 21 < 5 * 50 ∧
    4 * 51 ^ 2 * 5 * 875 = 867 * 50 ^ 2 * 21 ∧ 867 < 875 := by decide

-- At beta = 51/50, 4 beta / (4 + 2 beta) < 7/10 and 12 beta (7/10) < 9.
theorem staple_moment_comparisons :
    10 * 4 * 51 < 7 * (4 * 50 + 2 * 51) ∧
    12 * 51 * 7 < 9 * 50 * 10 := by decide

-- v0 = 9 (5/14)^2 + 5 (9/14)^2. The bracket in (18) is 4+1+2v0 over 48.
theorem paired_endpoint_cost :
    9 * 5 ^ 2 + 5 * 9 ^ 2 = 45 * 14 ∧
    (5 * 14 + 2 * 45) * 21 = 5 * 48 * 14 := by decide

-- The factor from the adjoint rotations is (10/64) (4) (2/3) = 5/12.
-- Equation (19) is [1 + (5/2 + 5*9/12)/4]/12.
theorem marked_bond_cost :
    10 * 4 * 2 * 12 = 5 * 64 * 3 ∧
    (48 + 30 + 45) * 192 = 41 * 48 * 12 ∧
    41 * 21 < 5 * 192 := by decide

-- beta/sqrt(3) < 3/5 and (3/5)(1+6/64) < 2/3.
theorem finite_box_comparisons :
    17 ^ 2 < 3 * 10 ^ 2 ∧
    5 * 51 * 10 = 3 * 50 * 17 ∧
    3 * (64 + 6) * 3 < 2 * 5 * 64 ∧
    3 * 4 ^ 2 < 7 ^ 2 ∧ 25 < 12 * 6 := by decide

end YM4DBNFull

#print axioms YM4DBNFull.window_and_response_budget
#print axioms YM4DBNFull.staple_moment_comparisons
#print axioms YM4DBNFull.paired_endpoint_cost
#print axioms YM4DBNFull.marked_bond_cost
#print axioms YM4DBNFull.finite_box_comparisons
