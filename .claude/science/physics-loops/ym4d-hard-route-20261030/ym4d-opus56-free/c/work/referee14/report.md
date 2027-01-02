# Referee report on Theorem 6 (Appendix C)

(Referee 14: fresh subagent, read `referee14/text.md`, that is Appendix C version 8 with the old two-step proof of Proposition C.4, and Section 1. Final message of the referee, saved without changes of content.)

## Verdict

I found no step that fails and no counterexample. Theorem 6 (a), (b) and (c) are proved as written, for d = 3 and d = 4. C.8, C.9, Remark 1.6 and the example in C.0 are also correct. There is nothing FATAL and no GAP. All findings are MINOR, and the same lemmas prove more than is claimed (last section).

## Findings (all MINOR)

1. **C.9, last paragraph (even L).** This is correct but should be written out. The boxes needed are (n'_i; 2n'_j) with 2n'_j up to 2^{k+2}n_j. So the bound is ε(n') <= 2·0.54·A_{d-1}(k,2), not c = 1. The conclusion "large even L, some σ(L)" is also weaker than necessary: every integer L >= 2n_μ works with the same σ (Addition 1).
2. **C.0 (4).** This is true, but by Addition 1 more follows. If the theory deconfines at a side L, the test fails for every box with some n_μ <= L/2.
3. **Theorem 6 (a), (c).** The condition "bounded ratios" is superfluous (Addition 2).
4. **C.0, "cannot be improved in general".** This is right for the factor 2 in 2n_μn_ν. It is not right for the 50 inside the logarithm, which can be 30 (Addition 3). The wording should say which constant is meant.
5. **C.8, "use only 1.5 and gauge invariance".** This is not exact. C.6 (a) and 1.4 also use ‖A_F‖ <= ‖F‖λ_0^t, that is, the pointwise positive kernel. It holds because w > 0, so only the sentence needs changing.
6. **The case ε(n) = 0.** The argument q → 0 is valid, but the case is trivial.
   - If w_{μν} is not constant, the character of a closed line in direction ν gives T_μ rank >= 2, so S_μ > 0 and ε(n) > 0.
   - So ε(n) = 0 only if all weights are constant.
7. **C.4, Step 2.** It is needed only for the finite-volume statement on 2^kn, not for (c) or the infinite-volume part of (b) (Addition 3).

## Derivation by hand

**Section 1**
- 1.2: S' <= min(S, S²) gives S <= 0.532d and d_i(E_in) <= 0.566d².
- 1.3 is an identity.
- The constants of Theorem 1 come out as 2.006, 4.037, 8.18 and 0.6·8.2² = 40.4 <= 50.
- 1.6: r(N) = ½r(E_iN) + ½d_i(N). Along the path every d is d_s(E_sN(s,S)) <= 0.6(8.2ε(2^{k-1}n))². Both directions follow.

**C.1**
- Both formulas in (Ca) hold.
- (a): -log(0.84)/0.08 = 2.18.
- (b): the positive vacuum is even.
- (c): Σμ_j² <= (Σμ_j)².
- (d): g(E_i²n) = 2g(E_in) - d_i(E_in) + d_i^{tw}(E_in), and d_i^{tw}(E_in) <= d_i^{tw}(n) <= d_i(n) + g(E_in).

**C.2, C.3**
- E_iN(i,S') = E_jN(j,S') holds, and c_f = 0.6, 2.415, 9.80, 40.4.
- (a): 10x_{m+1} <= (10x_m)², starting from ε(2^{k-1}n).
- (b): the start y_{m-1} lies in x_{m-1}, since m-1 >= k-1. Then 2.42·0.0004 = 0.00097.
- (c): the increment is 2·0.6·0.0004 + 0.001 = 0.00148, and the sum is 0.0635. The numbers y' need only m+1 >= k and p >= m+1.

**C.4, Step 1**
- The base case is 0.54·0.0041·4 = 0.00886.
- d_1(B') <= 0.0041 if m' >= k, and <= 0.0804 if m' = k-1.
- Then o <= 1.11·10^{-4}, g <= 2.7·10^{-4}, and the total is 9·2.7·10^{-4} + 5.006·10^{-3} = 0.0075.
- The transverse error index is k+m-1 >= m, as C.3 (b) requires.

**C.4, Step 2**
- The three cases exhaust max(k,m) <= p <= k+m.
- At each doubling the doubled side has exponent j and the other has exponent <= j+1. So C.3 (c) applies with j in the role of m, or its 0↔1 version.
- p-1-j <= j+1 gives d <= 0.0201·4.
- The case m < k is the same theorem with names exchanged, because o(n) is the same number from both directions. For d = 3 there is one transverse step.

**C.5**
- The Hölder exponents are right: (n_1-R)/(1-θ) = n_1.
- ‖M‖² = 2, Tr(K̂𝐏)^{n_0} = 4c_RZ, and the inserted loop is the inverse of U_C.

**C.6**
- (a) is correct for every integer M >= N_i.
- (b): 32.94/50 = 0.66 and 15.3·0.02 = 0.31.
- (c): the reduced box has s smaller by at least 1, and 2 + 0.6·0.1 = 2.06.
- (Cc) and the recursion for A_l are correct, including the range k+c+1 for E_iN.
- (d) uses only directions >= 1 and starts from x_K with K >= k-1.

**C.7**
- The constant c does not depend on r.
- 2^{2k-1} = N_0N_1/(2n_0n_1), and 8^{1/2} < 3.
- For (c), the box [k,m;m,m] lies in the range of C.4.

**C.8**
- C.1 (d) holds for each l, because w(z^l·) > 0 and Z^{(l)} <= Z.
- The remaining sectors add at most O, so the prefactor is 3.
- (3δ²)^{1/2} <= 2δ.

**C.0**
- The path for Φ, 0.0693/64 = 1.08·10^{-3}, r_j, c^A and ε = 8r^{2m²}(1+o(1)) are all correct.

## Checks by program

The scripts are in `work/referee14/scratch`.

| Check | Outcome |
|---|---|
| Propagating only the lemma inequalities; all claims of C.3 and C.4, exponents <= 9 (d=4) and <= 14 (d=3), five values of q | 0 violations; worst C.4 ratio 0.845 at [1,1;3,3] |
| The text's own path in C.4, 1 <= k <= m <= 70, all p | hypotheses hold at all 1.15 million doublings; max d = 0.0804 |
| Exact theories: Z_2, Z_3, Z_4, Q_8, D_4 (d=3) and Z_2 on 2^4 (d=4) | twists agree between time directions; C.1 (a), (b), (d) and C.5 hold; C.5 (a) is saturated |
| C.4 on exact Z_2 theories that pass the test | 41,678 boxes, worst o/bound 0.010 |
| 1.2, 1.3, (Cb), (Cc) with arbitrary sides | 8000 cases, all ratios <= 1 up to rounding |
| C.6 (a), including odd M | 5040 cases, worst ratio 0.12 |
| SU(2) with only β_01 ≠ 0 | ε and σ as stated; 644 passing boxes, σ/exact <= 0.957 |

Two apparent violations (ratios 1.006 and 580) were double-precision cancellation. Exact rational arithmetic, or a formula without subtraction, gave ratios below 1.

**Attempts to refute**
- For deconfined, strongly anisotropic Z_2 theories, including sides 1, ε never fell below 1.386 = log 4 (d=3) or 2.08 = log 8 (d=4). These are the values of 1.6 with D = 2^{d-1}.
- Z_2, d = 3, β_01 = 0 is a 2d Ising model with a true deconfinement temperature. Of 6000 random boxes, 184 pass, none of them where 1/(2n_2) is deconfined.

## Not checked

- Theorem 3 and Section 7.
- All literature statements and the novelty claim.
- The remarks on the project record.
- SU(2) numerics beyond the solvable case, and U(1).
- C.1 (c) was checked only by hand.

## Stronger statements from the same lemmas

**Addition 1: (c) holds for every integer L >= 2n_μ, with the same σ_{μν} and prefactor 2.** Take μ = 0, 2^kn_0 <= L < 2^{k+1}n_0, L = (1-s)2^kn_0 + s2^{k+1}n_0, and X_m = q^{2^{m-1}L/n_0}.
- *Fixed side L.* (Cc) with j = 0 gives x_k <= 2(0.004+0.0108)q_k + 0.0045q_k <= 0.035q_k <= 1/100. Then C.3 goes through with L fixed: y_p <= 0.003q_p for p >= m >= k+1, and d_1 <= 0.036·4^{p-m-1}q_m for m >= k.
- *Start.* Tr T_0^L(1-C_1)/2 is log-convex in L, so o(L;·) <= o[k,·]^{1-s} o[k+1,·]^s (1+S_0[k,·]). At m = k, p = 2k+2 this gives o <= 0.037X_k.
- *Induction with p = k+m+2.* Doubling direction 1 gives o <= 0.0016X_m. Two transverse doublings give g <= 9·0.0033X_m + 5.006·0.003q_{k+m} <= 0.045X_m, because q_{k+m} <= X_m. So o <= g/2 <= 0.037X_m.
- C.5 (a) then gives 2e^{-σLR}. Exact Z_2 data for 318 boxes with L <= 7 agree.

**Addition 2: no ratio condition in (a).** If N_μ >= 2^Kn_μ for all μ, K >= 4, |F| <= 1, and F uses at most 2^{K-1}n_i steps in each direction i, then |<F>_N - <F>_∞| <= 3q_{K-1}.
- Order the directions by K_μ = ⌊log_2(N_μ/n_μ)⌋. Raise all sides to 2^{K_0}, set side 0 to N_0, raise the others to 2^{K_1}, set side 1, and so on.
- 1.3 also gives d_f(N) <= ½d_f(E_iN) + d_i(N).
- With this and (Cc), fixing one side changes the number u of C.2 to at most 3.08u + 0.98u². Between these steps u → 10u².
- The costs sum to at most 2.6q_{K-1}. The same argument with one fixed side covers (c).

**Addition 3: σ_{μν} can be log(1/(30ε(n)))/(2n_μn_ν) >= 0.60/(n_μn_ν)** in the infinite-volume part of (b) and in (c) for L = 2^kn_μ. Put P = 30ε(n) and use p = k+m+2 in Step 1.
- *Base.* d_1[1,1;4,4] <= 157ε², so o <= 0.0942P².
- *Step.* a_new <= 9.1e^{d_1}a_old² + 0.0013, with d_1 <= 0.0164 if m' >= k and <= 0.322 if m' = k-1.
- This closes: a <= 0.084 at (k,k+1), <= 0.09 at (k,k), <= 0.067 beyond.
- For (c) use the boxes [k,m;k+m+2,k+m+2] with m → ∞, whose side ratios are bounded. Then let k → ∞ for (b), using C.5 (b). Step 2 is not needed.
- The lemma program confirms the bound for exponents <= 13 (d=4) and <= 18 (d=3).

**Addition 4: spatial loops at temperature 1/(2^kn_0) obey the same area law.**
- For d = 3, start from C.4 at 2^kn and double directions 1 and 2 alternately. All d are bounded by C.3 (a).
- For d = 4 the lemma program confirms the same bound for k <= 4 and other exponents <= 10. I did not write out that proof.
