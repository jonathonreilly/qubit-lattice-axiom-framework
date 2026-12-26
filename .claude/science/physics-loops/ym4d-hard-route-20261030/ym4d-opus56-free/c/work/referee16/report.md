# Referee report on Theorem 6 (Appendix C, version 9) with Sections 0 and 1

(Referee 16: fresh subagent, read `referee16/text.md`, that is the setting, Theorem 1, Section 1 and Appendix C of version 9 as it stood before the shorter proof of C.6 (b), the explicit rate in (a), and the bound for states with electric flux in (b) were added. The mention of the Lean files and the last paragraph of C.9 had been taken out of the text. Final message of the referee, saved without changes of content.)

## VERDICT: proved as written

This covers Theorem 1, Remark 1.6, Theorem 6 (a)-(c), the spatial-loop remark after C.7, and C.8. I found no step that does not follow. Consequence (2) also rests on Theorem 3, which is not in the file.

## FATAL ERRORS / GAPS
None.

## MINOR POINTS
1. **C.0, after Theorem 6:** "(the number 50 can, see C.9)". C.9 says nothing about the number 50. Delete the reference or prove the claim. What the text does give is a constant 0.6·8.2² = 40.4 (d = 4) or 10 (d = 3, Lemma C.2 with f = 3) in the recursion of Theorem 1. For σ, the constants in C.3 and C.4 would have to be redone.
2. **Consequence (1):** "tori with four equal sides 2^kD" needs k >= 1.
3. **C.7(c), end:** the case ε(n) = 0 is claimed in the theorem but argued only in (b). Add that q ∈ (0,1/2] is arbitrary here too. The case is empty anyway. If some weight in the plane (μ,ν) is not constant, T_μ has a second positive eigenvalue on e^{V/2}·(closed ν-line character), so ε(n) > 0.
4. **C.3(c), d = 3:** "which is smaller" is true, but not term by term. The additive sum is 0.000129 q_m, not 0.0001 q_m. It is absorbed because 2^{p-m-1} replaces 4^{p-m-1}. One line is missing.
5. **Remark after C.7, d-1 = 2:** C.3(b),(c) are then empty, and step (i) of C.4 must use d_1(B') = x_{m'} <= 0.02 q_{m'}. Say so. I checked that it closes.
6. **C.7(a) and Step 3:** state the smallness used, u <= 4^{1-d}/100 and x^L_m <= 4^{2-d}/100.
7. **C.4(i):** say that the induction hypothesis covers both orders of (k,m'), since m' = k-1 < k occurs.
8. **Lemma C.2:** "f <= 4" should be "f <= d".
9. **Notation:** N is a box, the order of z, and N(L). The letters p, K and T are also overloaded.

## WHAT I CHECKED

**Constants.** I recomputed 62 numerical inequalities; all hold in the direction used.

**Index bookkeeping.** A program computed the best bounds implied by 1.2, 1.3, C.1, (Cc) and Hölder on all boxes with exponents 0..9. It ignored the text's order of steps, and ran for d = 3, 4 and four values of q. No claim is exceeded. Worst bound/claim ratios:

| Claim | Worst ratio |
|---|---|
| C.3(a), (b) | 1 at the base case (by definition), otherwise 0.977 |
| C.3(c) | 0.954 |
| C.4 | 0.845 |
| (Cd) | 0.598 |
| (Ce) | 0.939 |
| x^L | 0.838 |
| (Cf) | 0.922 |

**(Cc).**
- With λ, λ' the top eigenvalues of T_j on the slices of N and E_iN: Z(N') <= λ^{N'_j}(1+S_j(N)) and Z(E_iN') >= λ'^{N'_j}.
- Also N_j(2logλ-logλ') <= d_i(N)+S_j(E_iN). The sign of the left side does not matter.
- In both uses the ratio N'_j/N_j lies in [1,2).

**C.3(b).** The start p = m-1 occurs in x_{m-1} <= 0.02 q_{m-1} <= 1/100. Then 2.42·0.02² = 0.00097 and 2.42·0.001² = 2.42·10^{-6}.

**C.3(c).** The recursion is v_{p+1} <= 4v_p + 0.00148 q_p. It uses y' for m+1 >= k at indices p-1 >= m and p >= m+1. The sum is 0.0635. The condition m >= 1 is needed for q_m <= 1/4, and it is assumed.

**C.4.**
- (i) m' >= max(1,k-1) and p' >= m'+1 both hold. d_1(B') <= 0.0804, and o <= 1.105·10^{-4} Q.
- (ii) gives 9g + 5.006y, and p'-1 = k+m-1 >= m, so the total is 0.0075 Q.
- (Ce) is 0.0354 for k = 1 and 0.0225 for k >= 2, where p'-1 >= k+1.

**C.5.**
- The slice product gives A_0Φ(U(T))A_R^{-1}, so M† inserts tr U_C^{-1}.
- The trace of Φ → AΦB is tr A·tr B, and ½‖M‖² = 1. The Hölder exponents are right.
- χC_0 = -C_0χ because exactly one link of the line changes sign.
- W <= (4c_R)^{T/n_0} is saturated at strong coupling.

**C.6(b).**
- k is taken relative to the shortest side. u(N°°) <= 3.12 u_{k-1} <= 4u, which is exactly the hypothesis for f-1.
- Locality passes on because N°°_i = 2^{k-1}N°_i >= N°_i.
- The sum 66 + 2.2 + 100(4^{f-1}-1) <= 25(4^f-1) holds.

**C.7(a).** Convergence is proved for all boxes with N_μ >= 2^K n_μ, with no relation between the sides. The rate is 2·25·4^d ε(2^{K-1}n) sup|F|.

**C.7(c).**
- Step 1 gives 0.034 q_k <= 0.0085.
- Step 2, m = k, needs C.4 for [k+1,k;2k+2,2k+2], which is exactly the largest allowed p. The result is 0.0363.
- The induction in m gives 0.0326 <= 0.037, using q_{k+m} <= X_m because L/n_0 < 2^{k+1}.
- The limit exponent is LR/(2n_0n_1).

**Spatial-loop remark.** Correct. Direction 0 only enters as a label. 50·0.035/4 = 0.4375 gives 0.413.

**C.8.** Nothing specific to SU(2) is used. For order N >= 3 the twisted weights are not symmetric under U → U^{-1}, but they enter only as a real positive multiplication operator. The extra sectors add at most O.

**Remark 1.6.** Correct. ε(n) <= 2^d r(n), and r(2^kn) <= 2δ_k.

**Statement versus proof.**
- They agree in hypotheses, quantifiers and constants (0.022 <= 0.03, √8 < 3).
- Part (c) is a statement about the limit with L and R fixed.
- The proof of (b) covers all T < N_μ, with prefactor 8^{T/N_μ}.

**Numerical attempts to refute.** There was no violation. Apparent excesses were round-off, and I re-tested or traced each one.

- **Exactly solvable SU(2) and U(1) theories, d = 3, 4 (300 theories; odd and unequal sides; ε up to 0.01):**

| Statement | Cases | Worst ratio |
|---|---|---|
| C.4 | 24,000 | 0.040 |
| (Cf) | 7,768 | 0.043 |
| Loops, finite volume | 198,900 | 0.467 |
| Loops, infinite volume | 198,900 | 0.934 |
| Polyakov pairs | 13,594 | 0.128 |
| C.5(b), 6,000 further random theories | 138,273 | 0.930 |

- **Finite groups on 3d tori (253 theories):** Z_2, Z_3, Z_4, Q8, D4, an order-16 group with centre Z_4, and Heisenberg-27. Z and all Z^{(l)} agree from the three directions to 10^{-13}.

| Lemma | Cases | Worst ratio |
|---|---|---|
| C.1(d) | 4,076 | 0.726 |
| (Cc) | 80,868 | 1.000 |
| C.5(a) | 17,348 | 1.000 (saturated by Z_2 at R = n_1/2) |
| C.5(b) | 2,576 | 0.952 |
| C.6(a) | 481,160 | 0.250 |

- **Interacting Z_2, d = 3 (about 220 theories, ε(n) = 0.01 or 0.001):**

| Statement | Cases | Worst ratio |
|---|---|---|
| C.4 | 1,170 | 0.013 |
| Loops on long tori | 1,699 | 0.25 |
| Polyakov pairs | 1,208 | 0.020 |
| C.6(b), odd and unequal N | 3,522 | 0.005 |

- **Interacting Z_2, d = 4, six independent couplings:** C.1(d) in 2,184 cases, worst 0.683. (Cc) in 85,392 cases, worst 1.000.
- **Theories known not to confine:** for 3d Z_2 with β >= 0.656 (L = 2 deconfined) and β >= 0.7614 (bulk), the smallest ε(n) over 59 boxes is 1.39 = 2 log 2. The test never passes, as the theorem requires. In d = 4, ε(1,1,1,1) → 3 log 2, which confirms D = 2^{d-1}.

The interacting tests are far from saturation. They test structure and direction; the constants rest on the arithmetic above.

## NOT CHECKED
- Theorem 3, Section 7 and "(7.2)".
- Every literature claim and citation. I used no web access.
- The statements about the project record, including (TUBE') and (FLUX-4).
- Interacting SU(2) numerically.

## STRONGER STATEMENTS (optional)
1. **Temporal loops at positive temperature.** In the state of (c), |<½ tr U_C>| <= 8^{T/L} e^{-σ_{μν}TR} for 1 <= T < L and all R. This is C.5(b) on the boxes of (Cf).
2. **Long transverse sides.** For integers M' >= 2M in a transverse direction i, the convexity behind C.1(d) gives g(M') <= (M'/M - 1)(g(2M) + S_i(M)). So the twist costs at most const·e^{-σA} per transverse area, for all long transverse sides. I tested the one-direction form on 828,025 cases, worst 0.944.
3. **d = 3.** Theorem 1 holds with 10 in place of 50.

## RUN LIMITS
- An early constants script had a bug (2^(2^l) for large l). It ran about two minutes before I stopped it and may have exceeded 1 GB.
- One run reached the ten-minute limit and was stopped.
- Two pairs of runs were submitted together and may have overlapped.

`text.md` is unchanged. All scripts are in `work/referee16/scratch`.
