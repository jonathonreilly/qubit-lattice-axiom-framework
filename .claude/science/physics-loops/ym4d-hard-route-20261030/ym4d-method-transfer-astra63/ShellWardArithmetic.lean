namespace R2456

theorem internalMargins : (8 + 2 < 2 * 8 ∧ 2 * 4 < 10 ∧ 1 + 2 < 10) := by decide
#print axioms internalMargins

theorem innerPrice : 1 + 2 < 2 * 4 ∧ 2 * 1 + 1 = 3 := by decide
#print axioms innerPrice

theorem quadField : (2^2 + 4 = 2 * (2^2) ∧ 2 * 2 = 4 ∧ 2 * 4 = 8) := by decide
#print axioms quadField

theorem wardMargins : (8 - 2 - 1 = 5 ∧ 4 - 1 = 3 ∧ 8 - 1 - 1 = 6 ∧ 8 > 2) := by decide
#print axioms wardMargins

theorem radialTerminal : 2 * 2 - 1 = 3 ∧ 2 * 3 - 1 = 5 := by decide
#print axioms radialTerminal

end R2456
