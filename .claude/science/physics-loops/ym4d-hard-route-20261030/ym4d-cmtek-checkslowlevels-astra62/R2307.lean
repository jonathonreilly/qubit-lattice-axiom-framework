/-! Cleared finite arithmetic for the hand proofs in row 2307. Init only. -/
namespace Row2307

/-- Double-angle and subtraction formulas for Machin's arctangent identity. -/
theorem machinRatios :
    2 * 5 * 12 = 5 * (5 ^ 2 - 1) ∧
    2 * 5 * 12 * 119 = 120 * (12 ^ 2 - 5 ^ 2) ∧
    120 * 239 - 119 = 119 * 239 + 120 ∧ 5 < 12 := by decide
#print axioms machinRatios

/-- 3.14 < 16(1/5 - 1/(3*5^3)) - 4/239, and 16/5 < 7/2. -/
theorem piEndpoints :
    3 * 5 ^ 3 = 375 ∧ 375 = 5 * 75 ∧
    314 * 375 * 239 + 4 * 100 * 375 < 16 * 74 * 100 * 239 ∧
    16 * 2 < 7 * 5 := by decide
#print axioms piEndpoints

/-- Sum through degree five and the geometric majorant for the tail of exp(1). -/
theorem expEndpoint :
    120 + 120 + 60 + 20 + 5 + 1 = 2 * 163 ∧
    720 * 6 = 4320 ∧ 60 * 72 = 4320 ∧
    (163 * 72 + 7) * 100 < 272 * 4320 := by decide
#print axioms expEndpoint

/-- The rational parts of the SA slope and Poisson comparisons. -/
theorem cutoffConstants :
    11 * 100 ^ 3 < 3 * 38 * 314 ^ 2 ∧
    2 * 272 * 38 * 10 < 21 * 100 ^ 2 ∧ 2 * 3 = 6 := by decide
#print axioms cutoffConstants

/-- Dyadic coefficients and the two- and three-scale pressure decompositions. -/
theorem dyadicWeights :
    ([1, 2, 3, 4] : List Nat).map (fun i => 2 ^ (4 - i)) = [8, 4, 2, 1] ∧
    2 ^ 3 = 8 ∧ 2 ^ 4 = 16 ∧ 2 ^ 8 = 256 ∧
    4 ^ 4 = 16 * 16 ∧ 8 ^ 4 = 16 * 16 * 16 := by decide
#print axioms dyadicWeights

/-- Time step and surviving weight on the cube and on all four shapes. -/
theorem timeSteps :
    3 * 2 + 1 = 7 ∧ 2 ^ (8 - 7) = 2 ∧
    ([0, 1, 2, 3] : List Nat).map
      (fun j => let s := 2 * j + (3 - j) + 1; (s, 2 ^ (8-s))) =
        [(4,16), (5,8), (6,4), (7,2)] ∧
    ([0, 1, 2, 3] : List Nat).map
      (fun j => let s := 3 * j + 2 * (3 - j) + 1; (s, 2 ^ (12-s))) =
        [(7,32), (8,16), (9,8), (10,4)] := by decide
#print axioms timeSteps

/-- Gaussian lower margin, and rational upper bound on exp(2*pi). -/
theorem gaussianMargins :
    8 * 24 ≤ 3 * 8 ^ 2 ∧ 4 * 24 - 1 = 95 ∧ 2 * 24 < 95 ∧
    272 ^ 7 < 1568 * 100 ^ 7 ∧ 1568 < 6000 := by decide
#print axioms gaussianMargins

end Row2307
