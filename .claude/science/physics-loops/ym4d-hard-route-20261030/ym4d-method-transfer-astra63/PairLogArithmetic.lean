namespace R2456

theorem historySplit : (32 * 2 = 64 ∧ 8 * 4 = 32 ∧ 4 * 2 = 8 ∧ 2 * 4 + 8 = 2 * 8) := by decide
#print axioms historySplit

theorem groupStep : (6 ≤ 3^3 ∧ 2 * 2 * 4 = 16 ∧ 3 - 1 = 2 ∧ 2 * 128 = 256) := by decide
#print axioms groupStep

theorem distances : (16 - 4 - 4 = 8 ∧ 8 > 3 + 1 ∧ 16 - 4 > 3 + 1 ∧ 8 + 3 = 11) := by decide
#print axioms distances

theorem gains : (8 - 1 = 7 ∧ 16 > 8 ∧ 2 * 1 * 4 = 8 ∧ 8 * 1 - 2 > 1) := by decide
#print axioms gains

end R2456
