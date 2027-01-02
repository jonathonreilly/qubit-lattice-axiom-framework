# Row 2206: check of row 2080 item (1), terminal contraction for the cubic defect

Status: done 2026-12-05.

Checker: Claude Opus 5.5 (laptop subagent), by hand, 2026-12-05. Record read at ~/ym4d-lead/clone commit fd587b26dbd2.
Sources: N = library/gap-phi-engine-astra62.md (row 2080 note; line numbers below are its lines);
ym4d-term/GapChain/CubicSeed.lean L169-172 (CubicSeedAlong), L144-146 (cubicDefect);
lean/gapchain/GapChain/Assembly.lean L33-38 (torusData_weight);
library/gap-purity-bootstrap-compare-astra62.md (row 1592) and -check-opus.md (row 1594).

## Plan
1. Read N lines 35-95 (the proof of (1), (2), (1a)) and check each line.
2. Inputs from rows 1592/1594 and 1930/1932; their check status.
3. Iteration counts by exact integer arithmetic; Lean kernel check of the count inequalities.
4. Own route: independent derivation of the single-axis step; numeric stress test on consistent trace models (guide only).

## 1. Line-by-line check of item (1) (note N = library/gap-phi-engine-astra62.md)

Notation as in N: F(x) = log Z(x), Z the untwisted periodic SU(2) Wilson integral with Haar
probability on links, x = four integer periods; a_i(x) = 2F(x) - F(D_i x); A(x) = 16F(x) - F(2x);
p(x) = F(x)/prod x_i; d_q(D) = Phi_q(D)/q^4 = D^4 [p(D) - p(qD)]; s_k = A(2^k D) on cubes.

| N lines | Claim | Verdict | Label |
|---|---|---|---|
| 35-40 | Statement (1): beta >= 0, integer D >= 3, integer q >= 2, d_q(D) <= 1/1600 => d_q(2D) <= 1200 d_q(D)^2 <= (3/4) d_q(D); 1120 and 7/10 for q = 2^h | HOLDS | PROVED (checked by me, by hand) |
| 42-46 | Definitions; e^{-a_i} = sum p_j^2 = P with p_j the normalized eigenvalue powers of the direction-i transfer; a_i >= 0; weights after doubling p_j^2/P | HOLDS, given input (I1) below | PROVED |
| 48 | Same constants for every compact simple group (positivity of the convolution from row 2072) | NOT CHECKED (outside this task; SU(2) only checked) | - |
| 50-55 | Single-axis step: z = -log P <= 1/12 => -log P' <= (288/527) z^2 <= (11/20) z^2. 1-P' = 2 sum_{j<k}(p_j p_k)^2/P^2 <= (sum_{j<k} p_j p_k)^2 * 2/P^2 = (1-P)^2/(2P^2) = (e^z-1)^2/2; e^t-1 <= t/(1-t/2); 288/529 z^2 <= 2/529; -log(1-y) <= y/(1-y) gives 288/527 | HOLDS; all constants recomputed. The step sum (p_jp_k)^2 <= (sum p_jp_k)^2 is an equality for two-state spectra, so 1/2 is sharp as z -> 0; the two-state supremum of (-log P')/z^2 on z <= 1/12 is 0.5463 < 288/527 = 0.5465 (float, guide) | PROVED |
| 57 | A(x) = 8a_1(x_0)+4a_2(x_1)+2a_3(x_2)+a_4(x_3) in any order; a_i(2x) <= c_0 A(x)^2 if A(x) <= 1/12 | HOLDS. Precisely: let w = 2x with period i halved; ordering with i last gives a_i(w) <= A(x) (all terms >= 0); single-axis step at the fixed transverse periods of w gives a_i(2x) = a_i(D_i w) <= c_0 a_i(w)^2 <= c_0 A(x)^2 | PROVED |
| 58-59 | Identity A(D_i x) = 2A(x) - 16 a_i(x) + a_i(2x) | HOLDS (expanded term by term) | PROVED |
| 61-67 | Induction 1 + c_0 A(x_{k+1}) <= (1 + c_0 A(x_k))^2; A(x_k) <= (41/40) 2^k s <= 41/500 < 1/12 for s <= 1/100, k <= 3 | HOLDS. 500/489 < 41/40; 41*12 < 500. Exact recursion value at s = 1/100: A(x_3) <= 0.08156 < 0.08333 (narrow but sufficient margin) | PROVED |
| 69-70 | (2): A(2x) <= c_0 (41/40)^2 s^2 * 120 = 66 (41/40)^2 s^2 = 69.34 s^2 < 70 s^2 | HOLDS. (Exact recursion gives 67.72 s^2 at s = 1/100.) | PROVED |
| 72 | Sublevel s <= 1/100 invariant (70/100 = 7/10); comparison with row 1592 (3375 s^2/(1-1/900)) | HOLDS | PROVED |
| 74 | Dyadic telescope d_{2^h}(D) = sum_{k<h} 16^{-k-1} s_k; s_0 <= 16 d; s_{k+1} <= 70 s_0 s_k; d(2D) <= 1120 d^2 | HOLDS | PROVED |
| 83 | p decreases in each period (l^t norms decrease in t); hence s_0 <= 16 d_q(D) for all q >= 2 | HOLDS (needs p monotone along the cube diagonal: change one coordinate at a time) | PROVED |
| 85 | s_{k+a} <= s_k; s_k <= s_0 (70 s_0)^{2^k - 1} | HOLDS | PROVED |
| 87 | N^4[p(N) - p(U)] <= s_k/15 for N = 2^k D, U >= N; with N = 2D, U = 2qD: d_q(2D) <= s_1/15 <= 70*256/15 d^2 = 1194.67 d^2 < 1200 d^2; 1200/1600 = 3/4 | HOLDS | PROVED |
| 76-81, 89-94 | (1a): T >= 8D => d_q(T) <= (7/15) d_q(D). Hoelder convexity of log Tr T^t in t, corner weights (2u/r')^4, (1+u)^4 <= (17/10)^3 + (17/7)^3 u^4 <= 5 + 15u^4, (7/10)^7 <= 7/80 | HOLDS. The bound d_q(T) <= s_k/3 (N = 2^k D <= T < 2N) holds for every k >= 0, not only k >= 3 | PROVED |
| 94 | Any output ratio Q >= 2; the input ratio only bounds s_0 | HOLDS | PROVED |
| 96 | Frozen side: q = 256, J = 6 doublings, n_0 = 64r, Phi_256(64D) < 1/1050 even from an input pair of ratio 2 | HOLDS. Minor: "the Lean definition permits this side when L is odd" is irrelevant; CubicSeedAlong (CubicSeed.lean L169-172) needs only 0 < n_0, 2 | n_0, 256 <= q. The (1a) route with k chosen by (7/15)^k q^4/1600 <= delta needs k = 19 steps at q = 256; the direct telescope needs only 2 steps of factor L for L >= 13 (section 3) | PROVED |

Scope corrections (to the FINISH row 2080 summary, not to the note):
- "every finite beta" should read "every finite beta >= 0". The proof needs the transfer to be a
  positive operator. For SU(2) at beta < 0 the character coefficients of e^{beta X} alternate in
  sign, the convolution is not positive, and p_j can be negative at odd periods. ARGUED (no claim
  that (1) fails at beta < 0; it is simply not proved there). Irrelevant to the witnesses, where
  betaAt > 0 (Inputs.beta_pos).
- Sides: integer D >= 3, any parity. No evenness is needed (same correction as check 1594, step 3).
- The defect is that of the FULL untwisted periodic Z (all eight electric sectors), as the row says.
  Item (1) does NOT apply to the neutral-projected Z_+ = Tr(P_0 T^t): in a crossed frame
  Z_+ = (1/4) Tr A^b (row 1592, section 2, lines 40-48 of that note), so its "spatial purity" is not
  bounded by 1 and the single-axis step fails. CITED (row 1592 section 2; checked by 1594 step 2).

Corrected statement of item (1) (no change of constants):
  SU(2) Wilson action, Haar probability on links, untwisted periodic tori, finite beta >= 0,
  integers D >= 3 and q >= 2. If d_q(D) = Phi_q(D)/q^4 <= 1/1600, then d_q(2D) <= 1200 d_q(D)^2
  <= (3/4) d_q(D). The hypothesis can be weakened to Phi_2(D) = 16 log Z(D^4) - log Z((2D)^4)
  <= 1/100 (equivalently d_2(D) <= 1/1600), because d_2(D) <= d_q(D) for q >= 2 (line 83), and the
  conclusion holds for every output ratio Q >= 2 (line 94).

Normalization: per-link and per-plaquette constants cancel in Phi_q (both logs shift by
6 q^4 N^4 c), so the Haar normalization and the action constant do not matter. PROVED.

## 2. Inputs to item (1), and their check status

(I1) Rectangular positive trace (the only external input). For each direction i and each
transverse box with sides >= 3, Z(x) = sum_j lambda_j^{x_i} for x_i >= 3, with lambda_j > 0
summable and counted with multiplicity.
- Lean: GapChain.Wilson.Assembly.torusData_weight (lean/gapchain/GapChain/Assembly.lean L33-38)
  with the spectrum of Transfer.lean L761 (weight a = tsum over PositiveSlot of val^a). It states
  this for time = first coordinate and any valid box R. Kernel-checked by the lead
  (lean/gapchain/RECEIPT-1f.md L19, L29: axioms [propext, Classical.choice, Quot.sound]). CITED.
- The other three directions follow from invariance of the Wilson integral under permutation of
  the axes (a lattice isomorphism that maps plaquettes to plaquettes and Haar to Haar). PROVED by
  hand (elementary); not in Lean.
- Rows 1592/1594: row 1592 section 2 states that W_per = Z is "an ordinary positive direct-sum
  trace in every frame" (Lemma W of gap-flux-exercise.md); check 1594 step 2 (2b) HOLDS, and
  1594 step 3 corrects "even L, t >= 4" to "integer sides >= 3". CHECKED by row 1594 (Claude Opus
  5.5, cross-provider for the astra author of 1592).

(I2) From rows 1592/1594 nothing else is used as a premise. The squaring rule (1592's f), the
order-independent telescoping Q = R_1^8 R_2^4 R_3^2 R_4 and the cycling idea are re-proved inside
N, lines 50-67, with sharper bookkeeping (A-identity instead of the four-ratio gate 449/450). The
citation of 1592/1594 at N line 40 is credit, not a logical dependency. The monotonicity of p
(row 1941 (1)) is also re-proved at N line 83.

## 3. Iteration counts (task 3)

Own route (sharper than iterating (1)): with s_0 <= 16 d(D) <= 1/100 and line 85-87,
  d_Q(2^J D) <= s_J/15 <= (1/1500)(7/10)^{2^J - 1} = (7/10)^{2^J}/1050,  any Q >= 2.
Consumer (CubicSeed.lean L169-172): Phi_q(n_0 L^K) <= (q-1)/81, i.e. d_q <= (q-1)/(81 q^4).
Iterating (1) itself instead gives d(2^J D) <= (3/4)^{2^J}/1200.

| q | doublings J (sharp bound) | J (iterating (1)) | n_0 |
|---|---|---|---|
| 256 | 6 (J = 5 fails this bound by a factor 14.35) | 6 | 64 r |
| L^3, L = 13, 15 | 6 | 7 | 64 r |
| L^3, 17 <= L <= 211 | 7 | 7 (L <= 79), 8 (L >= 81) | 128 r |
| L^3, 213 <= L <= 33863 | 8 | 8 | 256 r |
| L^3, larger L | 9 for L up to about 8.6e8 (float estimate, guide); in general the least J with 2^J >= log(81 L^12/(1050 (L^3-1)))/log(10/7), i.e. J ~ log2(25.2 ln L) | | 2^J r |

Exact: PROVED by integer arithmetic, Lean kernel-checked (section 5). The thresholds are
monotone in L because (q-1)/q^4 decreases in q >= 2 (PROVED, elementary).

Steps of factor L instead of 2 (keeps the account form n_0 = 2L^m when r = 2L^m): with
T = L^a D and k = floor(log2 L^a), d_q(T) <= s_k/3 <= (1/300)(7/10)^{2^k - 1}. For every admitted
L >= 13, a = 2 steps suffice at q = 256 and at q = L^3 (L = 13: k = 7). One step suffices at
q = 256 once L >= 65. PROVED; L = 13 case Lean-checked. The note's own (1a) iteration with the
linear factor 7/15 needs 18 steps at q = 256 (19 with the margin delta = (q-1)/162), 27 at
q = 13^3.

Consumer conditions after doubling (CubicSeed.lean L169-172, L213-219):
- n_0 = 2^J r > 0 and even for every positive integer r once J >= 1 (r need not be even). HOLDS.
- Same q: the output ratio is free (line 94), so the consumer's q is kept. HOLDS.
- Same witness cutoffs: every doubling is at the same beta = betaAt(L,M,K_j,g_0) and the same K_j;
  n_0 depends only on r and L, not on j; "frequently in j" is preserved. HOLDS. The witnesses are
  fixed before n_0 and q (su2_fixed_observable_gap_of_cubic quantifies "forall n_0 q" after them).
- Side >= 3 at every stage: D = r L^{K_j} >= 13. HOLDS.

## 4. Own route and stress test

- Single-axis step by a second route: with m = max p_j, 1-m <= 1-P, and after squaring
  1 - P' <= 2 (1 - m') <= 2 (1-m)^2 / P. This gives the same quadratic form with constant about 2
  instead of 1/2. It confirms the structure, not N's constant; N's constant was checked directly
  (sharp at two-state spectra). PROVED.
- Iteration bound: derived directly from the telescope (section 3) rather than by iterating (1);
  both give J = 6 at q = 256.
- Guide only (floating point, scripts in cmte-contraction-opus/): stress.py tests the single-axis
  step on 20000 random spectra with exact rational purities (worst ratio 0.5447 <= 0.55) and (1)
  and (2) on 30000 random models that satisfy the per-direction trace structure exactly
  (F = sum m(x) log(1 + sum c_n mu_n^{a(x)}) with m, a products over complementary axis sets):
  10692 hits with d <= 1/1600; worst d(2D)/d(D)^2 = 0.296 (bound 1200); worst A(2x)/A(x)^2 = 0.014
  (bound 70). No counterexample. (Extensivity in consistent models keeps the true ratios far
  below the worst-case constants.) Output: cmte-contraction-opus/stress.out.
- No finite counterexample to (1) exists on the stated scope, since the proof holds.

## 5. Lean (Mac mini, ~/lean-replay/r2206/R2206Counts.lean; copy in cmte-contraction-opus/)

Lean 4.36.0 (commit 611c117bfaf7), `lean -j1 -M 4000`, plain `decide`, started at 68% free
memory. Exit 0. Verbatim axiom output:
```
'R2206.q256' does not depend on any axioms
'R2206.qL3' does not depend on any axioms
'R2206.lsteps' does not depend on any axioms
'R2206.chain' does not depend on any axioms
```
Contents: q256 (J = 6 passes, J = 5 fails); qL3 (J = 6 at L = 15 passes, at L = 17 fails; J = 7 at
L = 211 passes, at L = 213 fails; J = 8 at L = 33863 passes); lsteps (169 D gives k = 7; passes at
q = 256 and q = 13^3); chain (1/1050 and 1/300 constants). Negative control: a false J = 5
inequality is rejected by decide ("proved that the proposition ... is false", exit 1).
The constants inside the proof of (1) were already kernel-checked in ym4d-phi-engine/PhiBounds.lean
(lead's replay); I recomputed them by hand and did not rerun that file.

## 6. Exact statement a neutral-sector calculation may use

Target (weakest form). For the fixed SU(2) release witnesses (L, M, g_0, K, ...), find a fixed
positive integer r such that, frequently in j, with D = r L^{K_j} and beta = betaAt(L,M,K_j,g_0):

    Phi_2(D) = 16 log Z(D^4) - log Z((2D)^4) <= 1/100,

where Z is the FULL untwisted periodic Wilson partition function (all electric sectors, neutral
and charged; any normalization). Equivalent: d_2(D) <= 1/1600. Implied by Phi_q(D) <= q^4/1600
for any q >= 2.

Consequence (PROVED here and in N): CubicSeedAlong L M g_0 (64 r) 256 K, hence Theorem CUB
(massGap_of_cubic). For the consumer at q = L^3 use n_0 = 2^{J(L)} r with J(L) from section 3
(6 for L <= 15, 7 for L <= 211, 8 for L <= 33863).

Cautions for the calculation:
- A bound on the neutral sector alone does not meet this target. Item (1) needs the full
  untwisted Z; the charged (nonzero electric flux, torelon) sectors must be bounded too. Item (1)
  does not apply to Z_+.
- Strength (ARGUED, agrees with N line 98 and the row's yardstick): the target and (CUB-SEED) are
  equivalent after a fixed change of physical side (factor 64, or 2^{J(L)}). It is a numerically
  looser gate (d_2 <= 6.25e-4 against d_256 <= 7.3e-10 at q = 256; Phi_2 <= 0.01 against row 1592's
  log(450/449) = 0.0022), not a weaker open problem. No band endpoint moves.

RESULT: Item (1) of row 2080 HOLDS (every line of N 35-94 checked by hand; constants 1/1600, 1120, 1200, 70, 11/20 recomputed), with scope corrections to the FINISH summary: beta >= 0 (not every finite beta), integer D >= 3 of any parity, full untwisted Z only (not the neutral Z_+); its only external input is the rectangular positive trace (Lean torusData_weight, first axis, plus axis permutation), and nothing from rows 1592/1594 is a premise beyond Lemma W's positivity (checked by 1594). The hypothesis weakens to Phi_2(D) <= 1/100; from it 6 doublings reach (q-1)/81 at q = 256 and 6/7/8 doublings at q = L^3 for L <= 15/211/33863 (Lean kernel-checked, no axioms), keeping n_0 even, q and the witness cutoffs. Nothing failed. The first unproved step is the entrance itself: Phi_2(r L^{K_j}) <= 1/100 for the full untwisted Wilson torus along the witness cutoffs (open; equivalent to CUB-SEED up to a fixed side factor).
