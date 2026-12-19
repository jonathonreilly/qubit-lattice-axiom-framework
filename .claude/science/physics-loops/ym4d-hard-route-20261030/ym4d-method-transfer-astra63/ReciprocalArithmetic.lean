namespace R2456

theorem deckHeightMargins :
    4 * 8 > 3 * (2 * (4 + 1)) ∧ 8 > 3 * 2 ∧
    6 * 8 < 5 * (2 * (4 + 1)) ∧ 8 < 5 * 2 ∧
    2 * 2 = 4 ∧ 2 * 4 < 3 * 4 ∧
    4 * 2 = 8 := by decide
#print axioms deckHeightMargins

theorem reciprocalSums :
    1 + 1 = 2 ∧ 1 + 2 = 3 ∧ (3 : Nat) < 8 ∧
    4 * 2 * 2 = 16 ∧ 2 * (1 + 1) = 4 := by decide
#print axioms reciprocalSums

end R2456
