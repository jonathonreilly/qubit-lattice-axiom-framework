/-
Row 2443 (cmtex-outside-port): exact integer checks for the constants of
Section 8 of library/prior/outside-port-2026-12-12.md.
Core Lean only, plain `decide`, no Mathlib, no native_decide, no sorry.
Every rational inequality p/q <= r/s (positive denominators) is stated
cleared of denominators as p * s <= r * q over Nat.

Propagation chain (row 2080): a_{k+1} = 70 a_k^2 from a_0 = 1/100, with
rational upper bounds a_1 = 7/10^3, a_2 = 343/10^5, a_3 <= 824/10^6,
a_4 <= 476/10^7, a_5 <= 159/10^9.
-/

-- 70 (1/100)^2 = 7/1000
theorem chain1 : 70 * 1 * 1 * 1000 ≤ 7 * (100 * 100) := by decide
-- 70 (7/1000)^2 = 343/100000
theorem chain2 : 70 * 7 * 7 * 100000 ≤ 343 * (1000 * 1000) := by decide
-- 70 (343/10^5)^2 <= 824/10^6
theorem chain3 : 70 * 343 * 343 * 1000000 ≤ 824 * (100000 * 100000) := by decide
-- 70 (824/10^6)^2 <= 476/10^7
theorem chain4 : 70 * 824 * 824 * 10000000 ≤ 476 * (1000000 * 1000000) := by decide
-- 70 (476/10^7)^2 <= 159/10^9
theorem chain5 : 70 * 476 * 476 * 1000000000 ≤ 159 * (10000000 * 10000000) := by decide
-- each step contracts: 70 a <= 7/10 when a <= 1/100 (70 * 1 * 10 <= 7 * 100)
theorem contract : 70 * 1 * 10 ≤ 7 * 100 := by decide

-- Proposition EQ-B, direction E => (B*): a_5 / 15 <= 1 / (40 * 96^3)
theorem eqB_up : 159 * (40 * 96 * 96 * 96) ≤ 1 * (15 * 1000000000) := by decide
-- Proposition EQ-B, direction (B*) => E: 2 * 15 * 64 / (40 * 96^3) <= 1/100
theorem eqB_down : 2 * 15 * 64 * 100 ≤ 1 * (40 * 96 * 96 * 96) := by decide
-- Proposition EQ-P, direction E => (P): (8/15) a_4 <= 1/28684
theorem eqP_up : 8 * 476 * 28684 ≤ 1 * (15 * 10000000) := by decide
-- Proposition EQ-P, direction (P) => E by Theorem OF: l = 2/28684 <= 1/100
theorem eqP_l : 2 * 100 ≤ 1 * 28684 := by decide
-- and 68 l^2 = 68 * 4 / 28684^2 <= 1/100
theorem eqP_down : 68 * 4 * 100 ≤ 1 * (28684 * 28684) := by decide
-- S4 neutral purity lemma: 45 / 2^17 <= 1/100, and a_5 <= 1/2^18 (room for the converse)
theorem s4_down : 45 * 100 ≤ 1 * 131072 := by decide
theorem s4_up : 159 * 262144 ≤ 1 * 1000000000 := by decide
-- the converse of Proposition EQ-N needs 8 a_5 <= 1/2^17, that is a_5 <= 1/2^20
theorem s4_up20 : 159 * 1048576 ≤ 1 * 1000000000 := by decide
-- S3 seed 1/1000 from the team's chain: a_3 <= 1/1000
theorem s3_up : 824 * 1000 ≤ 1 * 1000000 := by decide
-- S3 => E: 1/1000 <= 1/100
theorem s3_down : 1 * 100 ≤ 1 * 1000 := by decide

#print axioms chain1
#print axioms chain2
#print axioms chain3
#print axioms chain4
#print axioms chain5
#print axioms contract
#print axioms eqB_up
#print axioms eqB_down
#print axioms eqP_up
#print axioms eqP_l
#print axioms eqP_down
#print axioms s4_down
#print axioms s4_up
#print axioms s4_up20
#print axioms s3_up
#print axioms s3_down
