namespace R2456

theorem tripleChange :
    4^3 + 4^2 + 4 + 1 = 85 ∧ 2^4 = 16 := by decide
#print axioms tripleChange

theorem separatedParts :
    1 * 1000 * 48 + 1 * 128 * 48 < 128 * 1000 ∧
    1 * 1000 * 16 + 2 * 48 * 16 < 48 * 1000 ∧
    1 * 1000 * 8 + 1 * 16 * 8 < 16 * 1000 ∧
    40 * 1000 < 100000 := by decide
#print axioms separatedParts

theorem lowerAndUpper :
    2 * 5 = 10 ∧ 6 * 2 * 2 = 24 ∧ 3 * 2 = 6 := by decide
#print axioms lowerAndUpper

end R2456
