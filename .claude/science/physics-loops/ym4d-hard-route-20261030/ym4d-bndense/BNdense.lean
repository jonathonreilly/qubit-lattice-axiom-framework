import Init

/- Optional kernel replay of the rational comparisons in FINISH row 2002.
   The covariance, twist, and staple estimates have written proofs. -/
namespace YM4DBNDense

theorem coupling_bounds :
    1011 * 50 < 51 * 1000 ∧ 51 * 100 < 119 * 50 ∧
    6 * 50 < 2 * 51 * 5 ∧ 51 ^ 2 * 20 < 21 * 50 ^ 2 ∧
    36 * 21 < 40 * 20 ∧ 40 * 3 ^ 2 < 20 ^ 2 := by decide

theorem staple_bounds :
    16 + 9 = 25 ∧
    8 * 25 + 16 * 4 * 5 + 12 * 4 ^ 2 = 712 ∧
    712 * 21 < 30 * 25 * 20 ∧
    3 * 30 * 32 = 15 * (3 * 24 + 4 * 30) := by decide

theorem source_budgets :
    (6 * 32 + 6 * 15) * 48 = 47 * 9 * 32 ∧
    (7 * 32 + 2 * 15) * 16 = 127 * 32 ∧
    (6 * 32 + 4 * 15) * 16 = 126 * 32 ∧
    47 * 127 < 126 * 48 ∧ 126 < 127 ∧ 127 < 8 * 16 ∧
    3 * 4 ^ 2 = 2 * 24 ∧ 24 < 25 := by decide

end YM4DBNDense

#print axioms YM4DBNDense.coupling_bounds
#print axioms YM4DBNDense.staple_bounds
#print axioms YM4DBNDense.source_budgets
