namespace R2456

theorem repetitions :
    2^4 = 16 ∧ 2 * 16 = 32 ∧ 4 * 16 = 64 ∧
    2 * 2 * 2 = 8 ∧ 8 * 2 = 16 := by decide
#print axioms repetitions

theorem slopes :
    8 - 2 ≥ 3 * (8 / 4) ∧ 8 - 1 > 8 / 4 ∧
    16 / 4 ≥ 4 ∧ 8 / 2 - 1 ≥ 8 / 4 ∧
    (4 * 8 + 8) = 5 * 8 ∧ 5 < 6 := by decide
#print axioms slopes

theorem erasing :
    1 * 256 < 3 * 128 ∧ 2 * 128 < 256 * 2 ∧
    4 * 32 ≤ 256 ∧ 4 * 8 ≤ 128 ∧ 2 * 8 ≤ 32 := by decide
#print axioms erasing

theorem slit :
    1 + 1 = 2 ∧ 2 + 1 = 3 ∧ 2 * 4 = 8 ∧
    3 < 8 ∧ 8 + 1 + 1 < 2 * 8 ∧ 8 > 1 + 1 ∧
    4 + 8 / 8 ≤ 5 ∧ 2^2 = 4 ∧ 2 < 3 := by decide
#print axioms slit

end R2456
