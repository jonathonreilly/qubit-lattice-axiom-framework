namespace R2456.BoxPrice
theorem stage : 2 * 128 = 256 ∧ 2 * 64 = 128 ∧ 4 * 32 = 128 := by decide
#print axioms stage
theorem costs : 1 + 2 + 36 < 40 ∧ 4 + 1 < 36 ∧ 2 < 5 := by decide
#print axioms costs
theorem precision : 40 + 2 < 128 ∧ 2 * 3 < 12 ∧ 3 + 2 < 12 := by decide
#print axioms precision
end R2456.BoxPrice
