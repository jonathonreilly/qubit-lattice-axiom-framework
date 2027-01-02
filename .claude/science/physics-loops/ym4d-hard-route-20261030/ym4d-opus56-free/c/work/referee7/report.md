# Referee 7 (fresh subagent, final main text, Sections 0-9). Report, saved from its final message.

Scope: Sections 0-9 read completely. Taken as given: Theorem A, Theorem 4, the [OA] comments and the named classical theorems.

**(A) Verdict.** Only MINOR points. Theorems 1, 2, 3 and the Corollary re-derived step by step; no step fails, no hypothesis is missing, no constant secretly depends on beta_M, beta_L, beta_T, k or M.

## (B) Points (all MINOR, none affects a theorem)
1. Lemma 3.4, Step 3, "The interpolation inequality": neither named nor proved. Repair: for 0 < delta <= 1 Taylor expansion at points m delta/5 gives |E^(j)(0)| <= C(delta^-j M_0 + delta^(5-j) M_5); take delta = min(1,(M_0/M_5)^(1/5)) and apply to z -> <v,E(z)>.
2. (5.1), "exp(C D^2 M^3 - c 2^k)": say that C, c are the constants of 6.5, fixed before K_1.
3. 6.1, "n is even, so p^(n/2) is a continuous function": p is already continuous; evenness only makes n/2 an integer. In 6.5 the same remark is needed for N/4 (integer because k >= 2).
4. Sections 0 and 9, r(beta_M)^2 "exponentially large": uses e^{c beta} <= r(beta), not in the quoted Theorem A. Only in remarks.
5. Section 8, U(1): add that the falsity of Theorem 2 does not settle the conclusion of Theorem 3, which behaves differently in d = 3 and d = 4.
6. Notation: l is a link and an eigenvalue l_h; k is the scale and the index in the gap definition; D, sans-serif D, D_l, D_X are four different objects.

## (C) Steps
Re-derived: 1.1-1.4 (step 5 gives 40.05 eps^2 <= 50 eps^2), 2.1-2.4, Lemma 3.1 (a)-(c), (3.1), Lemma 3.2, 3.3, Lemma 3.3, Lemma 3.4 Steps 1-3, Lemmas 3.5, 3.6, Cor. 3.7, Lemma 4.1, 5.2 (all 15 error terms covered by (5.1)), Prop. 5.1, 6.1 (matrix Lieb-Thirring taken as known), Lemma 6.2, polarization, (6.2), 6.4, 6.5, Section 7 for d = 4 and d = 3. Not checked: Theorem A, Theorem 4, [OA].

## (D) Attempts at refutation (none succeeded)
Shift coefficient for small beta_M: alpha_Y = 2d rho^4 to leading order, agrees with a direct plaquette expansion of log Z. Z_2, d = 3: the predicted coefficient is 1 - m^2 with Yang's magnetization m, confirmed numerically. Limits beta_M -> 0, beta_M large, beta_L far above the bound, beta_T at the end of its interval (50 eps = 0.193 < 1/5), d = 3.
Compact U(1): the proof fails at Theorem A; the other steps carry over with changed constants. d = 4, large beta_M (heuristic, duality at beta_T = 0): stack of rough surfaces, so the conclusion of Theorem 3 should be false. d = 3 (heuristic): the dual is a 3D height model, expected to be always smooth, so the conclusion of Theorem 3 is expected to hold there although this proof breaks and Theorem 2 is false.

## (E) Numerical tests (scratch/, plain python3; finite groups, tiny lattices)
1 all explicit inequalities of Sections 1-7 hold; K_1 >= 10^26 confirmed (5.6*10^26 at k = 129). 2 complex bond estimate: no violation in 2*10^5 samples (worst 0.254 against 1/2); substitution identities to 2*10^-15. 3 explicit f_j: E(f_j)/log a between 0.93 and 1.29 for 8 <= a <= 256. 4 Lemma 4.1 on a grid beta_L = 5 to 10^4, n <= 64 beta_L. 5 T_2 >= 0 for S_3 and Q_8. 6 S_3, Q_8, d = 3: traces in the two directions agree to 4*10^-14; Lieb-Thirring, covariance, positivity of overlaps, lower bound of Prop. 5.1 hold. 7 (6.2) holds as a matrix inequality for S_3; eigenvalues of B above rho' dominated one by one. 8 Lemmas 3.2, 3.5 for S_3: spread of overlaps over all 36 twists at most 0.03 s, allowed 17 s. 9 Z_2: sheet overlap equals Yang's m to 5*10^-12; shift slope 0.007614 against exact 0.007622. 10 S_3, d = 4 face, Lemma 3.6: brute force agrees with Tr(E_v*E_v) to 10^-11, Z[v] <= Z[1].
