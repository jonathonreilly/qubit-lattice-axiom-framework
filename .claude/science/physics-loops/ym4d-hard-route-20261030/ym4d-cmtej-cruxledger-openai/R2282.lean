import Init

namespace Row2282

theorem modelDenominators :
    (2 : Nat) ^ 3 = 8 ∧ 2 ^ 7 = 128 ∧ 2 * 128 = 256 ∧
    4 ^ 4 = 256 ∧ 256 + 1 = 257 ∧ 256 < 7688 := by decide
#print axioms modelDenominators

theorem frozenBins :
    16 * (7689 : Nat) < 2 ^ 20 ∧ 5 * 32 * (7689 : Nat) < 2 ^ 40 ∧
    8 * (514 : Nat) < 2 ^ 20 ∧ 514 < 32 * (7689 : Nat) := by decide
#print axioms frozenBins

theorem traceBudgets :
    2 * (8 + 4 + 2 + 1) * (100 : Nat) = 3000 ∧
    3000 < (6000 : Nat) ∧ 2 * (6000 : Nat) = 12000 := by decide
#print axioms traceBudgets

theorem photonMargin :
    4 * (49 : Nat) < 11 * 18 ∧
    (11 : Nat) ^ 7 < 1568 * 4 ^ 7 ∧ 1568 < (6000 : Nat) := by decide
#print axioms photonMargin

end Row2282
