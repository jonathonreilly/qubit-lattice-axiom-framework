/-
Row 2445 (second check of row 2443, outside-work port check):
Exact integer replay of all 16 theorems of `R2443.lean` plus 10 additional
exact integer inequalities for the corrected / tightened comparison proofs.
Core Lean 4.36.0 only, plain `decide`, no Mathlib, no native_decide, no sorry.
-/

-- === Part 1: Verbatim replay of R2443.lean (16 theorems) ===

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
-- each step contracts: 70 a <= 7/10 when a <= 1/100
theorem contract : 70 * 1 * 10 ≤ 7 * 100 := by decide

-- Proposition EQ-B, direction E => (B*): a_5 / 15 <= 1 / (40 * 96^3)
theorem eqB_up : 159 * (40 * 96 * 96 * 96) ≤ 1 * (15 * 1000000000) := by decide
-- Proposition EQ-B, direction (B*) => E: 2 * 15 * 64 / (40 * 96^3) <= 1/100
theorem eqB_down : 2 * 15 * 64 * 100 ≤ 1 * (40 * 96 * 96 * 96) := by decide
-- Proposition EQ-P, direction E => (B_deg): (8/15) a_4 <= 1/28684
theorem eqP_up : 8 * 476 * 28684 ≤ 1 * (15 * 10000000) := by decide
-- Proposition EQ-P, direction (B_deg) => E by Theorem OF: l = 2/28684 <= 1/100
theorem eqP_l : 2 * 100 ≤ 1 * 28684 := by decide
-- and 68 l^2 = 68 * 4 / 28684^2 <= 1/100
theorem eqP_down : 68 * 4 * 100 ≤ 1 * (28684 * 28684) := by decide
-- S4 neutral purity lemma: 45 / 2^17 <= 1/100, and a_5 <= 1/2^18
theorem s4_down : 45 * 100 ≤ 1 * 131072 := by decide
theorem s4_up : 159 * 262144 ≤ 1 * 1000000000 := by decide
-- Proposition EQ-N converse: a_5 <= 1/2^20 (so 8 a_5 <= 1/2^17)
theorem s4_up20 : 159 * 1048576 ≤ 1 * 1000000000 := by decide
-- S3 even-side seed 1/1000 from the team's chain: a_3 <= 1/1000
theorem s3_up : 824 * 1000 ≤ 1 * 1000000 := by decide
-- S3 => E (for n >= 4): 1/1000 <= 1/100
theorem s3_down : 1 * 100 ≤ 1 * 1000 := by decide

-- === Part 2: Additional / corrected constants for Row 2445 check (10 theorems) ===

-- EQ-B for (B**) (psi_s(T_0) <= 2 log Z_s(T_0) <= 2 a_5 / 15 <= 1 / (40 * 96^3))
theorem eqB_starstar_up : 159 * (80 * 96 * 96 * 96) ≤ 1 * (15 * 1000000000) := by decide
-- EQ-P for S1 (M°): psi_{16D} <= 2 X(16D) <= (16/15) a_4 <= 1/4097
theorem eqM_deg_up : 2 * 8 * 476 * 4097 ≤ 1 * (15 * 10000000) := by decide
-- EQ-P reverse from S1 (M°): psi_T <= 1/4097 => Phi_2(2T) <= 68 / 4097^2 <= 1/100
theorem eqM_deg_down : 68 * 1 * 100 ≤ 1 * (4097 * 4097) := by decide
-- EQ-P on S1's pinned dyadic rung T_* 2^n in [32D, 64D): 8 * 2^4 * (a_5 / 15) <= 1/28684
theorem eqP_rung_up : 128 * 159 * 28684 ≤ 1 * (15 * 1000000000) := by decide
-- Non-dyadic / unaligned-to-aligned cube interpolation for X in [32D, 64D): (256/15) a_5 <= 1/100
theorem unaligned_to_aligned : 256 * 159 * 100 ≤ 1 * (15 * 1000000000) := by decide
-- S3 power-of-two seed D_beta[2^w] <= 1/1000: k = 3 (factor 8) fails (256/15) a_3 <= 1/1000
theorem s3_pow2_fail_k3 : 256 * 824 * 1000 > 15 * 1000000 := by decide
-- S3 power-of-two seed D_beta[2^w] <= 1/1000: k = 4 (2^w in [16D, 32D), factor < 32) holds
theorem s3_pow2_up_k4 : 256 * 476 * 1000 ≤ 1 * (15 * 10000000) := by decide
-- S3 even-side seed at n = 2: one S3 doubling gives D_beta[4] <= 250 / 1000^2 <= 1/100 (side 4 >= 3)
theorem s3_n2_double : 250 * 1 * 1 * 100 ≤ 1 * (1000 * 1000) := by decide
-- EQ-N (ii) purity step at delta = 2^-20: 2 * 2^-20 + 2 * 2^-40 <= 2^-17 (cleared of 2^40)
theorem s4_eqn_pi0_up : 2 * 1048576 + 2 ≤ 8 * 1048576 := by decide
-- Spectator example E2': 8 / 3^6 = 8 / 729 > 1/100 (so 8 e^-6 > 1/100 since e < 3)
theorem e2_spectator_low : 8 * 100 > 729 := by decide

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
#print axioms eqB_starstar_up
#print axioms eqM_deg_up
#print axioms eqM_deg_down
#print axioms eqP_rung_up
#print axioms unaligned_to_aligned
#print axioms s3_pow2_fail_k3
#print axioms s3_pow2_up_k4
#print axioms s3_n2_double
#print axioms s4_eqn_pi0_up
#print axioms e2_spectator_low
