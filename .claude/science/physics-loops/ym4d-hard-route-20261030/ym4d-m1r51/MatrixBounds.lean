import Init

/- Closed arithmetic from row 2006. The operator and probability arguments
   are the written proofs in library/gap-m1r51-astra62.md. -/
namespace YM4DM1R51

theorem zeroField :
    51 * 49 = 2499 ∧ 7 * 1250 < 4 * 2499 ∧ 3 * 4 ^ 2 < 7 ^ 2 := by decide

theorem tiltedMeans :
    2 * 3 * 7 = 3 * (4 * 3 + 2) ∧
    2 * 2 * 13 = 4 * (6 * 2 + 1) ∧
    51 * 13 * 20 < 9 * 25 * (4 * 13 + 8) ∧
    10 * 9 ^ 3 < 20 ^ 3 := by decide

theorem forestBudget :
    51 ^ 2 * 20 < 21 * 50 ^ 2 ∧
    21 * 4 * 40 = 3 * 20 * 7 * 8 ∧
    49 * 37 = 1763 + 50 ∧
    7 * 1000 < 4 * 1763 := by decide

theorem slabBounds :
    3 * 15 ^ 2 < 26 ^ 2 ∧
    26 * 10 * 50 < 17 * 51 * 15 ∧
    2 * 49 = 5 * 17 + 13 ∧
    2 * 6 ^ 2 = 72 ∧ 25 ^ 2 + 6 ^ 2 = 661 := by decide

theorem squareHarmonics :
    40 * 21 ^ 3 < 80 ^ 3 ∧ 9 * 20 < 10 * 19 ∧
    20 * 7 ^ 3 < 20 ^ 3 ∧ 50 * 7 ^ 4 < 20 ^ 4 ∧
    (4 * 50 + 10) * 9 * 5 < 50 * 200 := by decide

theorem squareMoments :
    21 ^ 2 * 5 < 4 * 6 * 10 ^ 2 ∧
    2 * (4 * 51) < 9 * 50 ∧ (4 * 51) ^ 2 < 18 * 50 ^ 2 ∧
    4 * 5 < 3 * 7 ∧ (9 + 24) * 5 < 3 * 64 ∧
    3 * 8 < 5 ^ 2 ∧ 29 * 107 < 2 * 20 * 80 ∧
    5 * (24 + 5) * 5 < 12 * 4 * 16 := by decide

theorem squareBudget :
    2 * 21 * 4 * 5 = 6 * 20 * 7 ∧
    500 * (3 * 3 ^ 2 * 40 + 5 * 40 + 3 * 3 ^ 3) < 11 * 40 ^ 3 ∧
    200 * (5 * 8 * 3 ^ 2 * 40 + 25 * 3 ^ 3) < 3 * 16 * 40 ^ 3 ∧
    49 * 37 = 1710 + 4 * 22 + 15 ∧ 170 < 171 := by decide

end YM4DM1R51

#print axioms YM4DM1R51.zeroField
#print axioms YM4DM1R51.tiltedMeans
#print axioms YM4DM1R51.forestBudget
#print axioms YM4DM1R51.slabBounds
#print axioms YM4DM1R51.squareHarmonics
#print axioms YM4DM1R51.squareMoments
#print axioms YM4DM1R51.squareBudget
