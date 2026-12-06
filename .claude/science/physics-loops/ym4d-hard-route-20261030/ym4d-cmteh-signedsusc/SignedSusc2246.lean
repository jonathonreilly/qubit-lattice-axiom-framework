/-
FINISH row 2246. Exact arithmetic used by the single-block comparison.
All exponents of beta are written in units of 1/400; denominators are cleared.
Only Nat comparisons, plain `decide`.
-/
namespace SignedSusc2246

/-- Chart log-density error: exponent -1/5 + 4/400 = -76/400 (r*N <= n^4 <= beta^(4/400)). -/
theorem chartErrorExponent : 80 - 4 = 76 := by decide
#print axioms chartErrorExponent

/-- Exclusion of the chart complement: beta*rho^2/(8nr) has exponent 80/400 - 2/400 = 78/400,
    which exceeds the exponent 4/400 of the dimension k plus a margin 1/400 for log beta. -/
theorem exclusionExponent : 80 - 2 = 78 ∧ 4 + 1 < 78 := by decide
#print axioms exclusionExponent

/-- Final error exponents (in 1/400): direct term 76-4, score Taylor term 80-8,
    score density term 76-10; all are at least 64 (that is, beta^(-0.16) or smaller). -/
theorem finalExponents : 64 ≤ 76 - 4 ∧ 64 ≤ 80 - 8 ∧ 64 ≤ 76 - 10 := by decide
#print axioms finalExponents

/-- Path constant: pi < 22/7 gives 3*pi^2 < 32, since 3*22^2 < 32*7^2. -/
theorem pathConstant : 3 * 22 ^ 2 < 32 * 7 ^ 2 := by decide
#print axioms pathConstant

/-- pi < 22/7 gives pi^2 < 10, since 22^2 < 10*7^2. -/
theorem piSqLtTen : 22 ^ 2 < 10 * 7 ^ 2 := by decide
#print axioms piSqLtTen

/-- With pi^2 < 10 and log 64 > 4: g1/3 - 1/(50 log 64) > 11/90 - 1/200 = 2110/18000 > 117/1000. -/
theorem slopeGap : 11 * 200 - 90 = 2110 ∧ 117 * 18000 < 2110 * 1000 := by decide
#print axioms slopeGap

end SignedSusc2246
