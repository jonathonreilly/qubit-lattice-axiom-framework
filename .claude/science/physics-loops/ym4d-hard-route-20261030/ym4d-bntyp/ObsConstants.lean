import Init

/-!
Closed natural-number checks for the hand inequalities of Theorem OBS, FINISH row 1995
(library/gap-bntyp-fable.md, Section 4.1, Steps 5 and 6). Units beta = 1, a = 5/2.
Run with Lean 4.36.0: lean ym4d-bntyp/ObsConstants.lean
Each declaration is a closed statement about natural numbers, proved by decide (kernel reduction).
The analytic steps (hidden spins, Griffiths' inequality, the response bound (4.1)) are in the note.
-/

namespace YM4DBNTyp

-- a^2 - 4 beta^2 = (3/2)^2 with a = 5/2; q = (a + 3/2)/2 = 2; r = 1/2.
theorem chain_constants : 5 * 5 - 4 * 4 = 3 * 3 ∧ 5 + 3 = 2 * 4 := by decide

-- n = 2: row sum (a + beta)/(a^2 - beta^2) = 2/3, i.e. (5/2 + 1) * 3 = 2 * (25/4 - 1).
theorem two_site_row_sum : (5 + 2) * 3 * 4 = 2 * 2 * (25 - 4) := by decide

-- tails beyond a window of six sites: (2/3) 2^(-6) / (1/2) = 1/48 and (2/3) 2^(-5) / (1/2) = 1/24.
theorem tails : 2 * 2 * 48 = 3 * 64 ∧ 2 * 2 * 24 = 3 * 32 := by decide

-- gamma_1 >= 2/3 - 1/48 = 31/48, gamma_2 >= 2/3 - 1/24 = 5/8, a gamma_1 = 155/96 > 4/3.
theorem window_sums :
    2 * 48 - 3 = 3 * 31 ∧ (2 * 24 - 3) * 8 = 5 * 3 * 24 ∧ 5 * 31 * 96 = 155 * 2 * 48 ∧ 4 * 96 < 155 * 3 := by decide

-- kappa = (4/5)(5/8) - (16/25)(1/3) = 43/150; kink exponent 8/25 > 43/150 > barrier exponent 1/5.
theorem exponents :
    (75 - 32) * 150 = 43 * 150 ∧ 43 * 25 < 8 * 150 ∧ 1 * 150 < 43 * 5 ∧ (43 - 30) * 1 = 13 := by decide

-- t = 200: 13 t/150 > 17 and 43 t/150 > 57.
theorem at_t_200 : 17 * 150 < 13 * 200 ∧ 57 * 150 < 43 * 200 := by decide

-- e > 2718/1000 gives e^17 > 2^24 and e^57 > 2^80.
theorem exp_17 : 2 ^ 24 * 1000 ^ 17 < 2718 ^ 17 := by decide
theorem exp_57 : 2 ^ 80 * 1000 ^ 57 < 2718 ^ 57 := by decide

-- (2 pi * 80)^(1/2) < 23 from pi < 22/7; 2 + pi/4 < 3.
theorem pi_bounds : 2 * 22 * 80 < 23 * 23 * 7 ∧ 2 * 28 + 22 < 3 * 28 := by decide

-- 7 * 320 * (3 * 2^(-80) + 23 * 2^(-24)) < 4/1000.
theorem total_bound : 7 * 320 * (3 + 23 * 2 ^ 56) * 1000 < 4 * 2 ^ 80 := by decide

-- e^(-omega) < 0.52 at eps = 13/20: 0.806^2 < 0.65, 0.591^2 < 0.35, 0.591 > 1 - 0.52 * 0.806.
theorem rate_bound :
    806 * 806 * 20 < 13 * 1000 * 1000 ∧ 591 * 591 * 20 < 7 * 1000 * 1000 ∧
    1000 * 100000 < 591 * 100000 + 52 * 806 * 1000 := by decide

end YM4DBNTyp

open YM4DBNTyp in
#print axioms exp_57
open YM4DBNTyp in
#print axioms total_bound
