-- Row 2317: exact rational comparisons behind the margin delta = (g1 - kappa)/2 > 0 used in C4/C6.
-- g1 = 11/(3 pi^2), kappa = 1/(4 log 2).  g1 > kappa  <=>  44 log 2 > 3 pi^2.
-- Analytic inputs (not checked here): pi < 22/7, and log 2 > sum_{k=1}^{7} 1/(k 2^k) (all terms positive).
-- Exact parts: the partial sum equals 9304/13440, it exceeds 56/81, and 3*(22/7)^2 < 44*(56/81).

theorem r2317_partialSumNumerators :
    13440 / 2 + 13440 / 8 + 13440 / 24 + 13440 / 64 + 13440 / 160 + 13440 / 384 + 13440 / 896 = (9304 : Nat) := by
  decide

theorem r2317_denominatorsDivide :
    13440 % 2 = 0 ∧ 13440 % 8 = 0 ∧ 13440 % 24 = 0 ∧ 13440 % 64 = 0 ∧ 13440 % 160 = 0 ∧
    13440 % 384 = 0 ∧ 13440 % 896 = (0 : Nat) := by
  decide

theorem r2317_log2Lower : 56 * 13440 < 9304 * (81 : Nat) := by
  decide

-- 3 * (22/7)^2 < 44 * (56/81)  <=>  3 * 22^2 * 81 < 44 * 56 * 7^2
theorem r2317_margin : 3 * 22 ^ 2 * 81 < 44 * 56 * 7 ^ (2 : Nat) := by
  decide

#print axioms r2317_partialSumNumerators
#print axioms r2317_denominatorsDivide
#print axioms r2317_log2Lower
#print axioms r2317_margin
