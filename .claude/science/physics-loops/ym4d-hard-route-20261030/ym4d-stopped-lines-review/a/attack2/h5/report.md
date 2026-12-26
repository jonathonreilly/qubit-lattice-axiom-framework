# H5: is TWO_CUTOFFS right, and does it supply an open input of our record?

Conventions. "p." = page of the November text (work/outside/nov15-text/cym.txt); * = page also looked at as an image.
TC = work/outside/canli-two/TWO_CUTOFFS.md; REF = work/outside/canli-two-ref/two-cutoffs_referee1_REPORT.md; ML1, B_PROOF, REDUCTION,
PAPER (v10), APPENDIX = the other files of the same outside project. LIB = record/library. "x:12" = line 12 of file x.
b = 4/g^2, C_0 = 3 pi^2/11 = 2.6917, 3/2 C_0 = 4.0376. "I checked" = I redid the step by hand or by program; "I read" = no more than that.

## 0. Verdict in short

**No false step found in Theorem A or Corollary B. Correct as far as I checked, RELATIVE to the November text (its one-step Theorem 7.1),
to ML1/P1 of the same outside project, and with the outside referee's repairs.** It is not a proof of a gap: the length bound that it consumes is open.

1. The dependence that its authors call the last open one ("read-off 2", TC:156, TC:179, REF:99, PAPER:151: "not displayed in the text") is displayed
   in the text: section 59.2-59.3, p. 483-488*. And the one lemma that is wrong as printed (Lemma 3) is not needed for Corollary B.
2. The idea, the exponent 3/2 and the place where it is used were in our record since 2026-11-15 (row 1010, LIB/prior/gap-o3-continuum-rg-read-opus.md:202)
   and as the frozen leaves M2b UV-RATE and M3-A IR-LOSSY (LIB/gap-crux-skeleton-combined.md:729-739, 760-769). New is the proof of what was marked missing there.
3. Use: relative to that text it closes (A1), in the weak form that the consumer reads and on the November family only, and it makes line X of plan 2583 unnecessary
   for the decision ((O) with 3/2 in place of 1+alpha). But (A2), alias IR-LOSSY, alias R+H, stays open with no method, so nothing moves at the crux.

## 1. Question 1: where could Theorem A fail?

**(a) Is the difference linear in the data, with a power of the scale? YES.** Checked by hand against the text.
- Both chains are started at their bare ends and end at the same unit-scale coupling. Below a level m_1 (a_{m_1} about bh_K^2 a_K) both use the SAME step maps
  (TC Lemma 2). So a power of the running coupling, which each single step does contain, is common to both and drops out. Left are
  X_{m-1} <= q_m X_m + d_m/(4 r_m), d_m <= d_{m-1} + (4 aa_m/3) X_m + (aa_m/r_m) d_m, d_0 = 0. I solved it again: TC Lemma 5 is right.
- The text has this two-ended scheme itself, with the same constants (1/3, 1/(4r_m)), (4a_m/3, a_m/r_m), but only qualitatively: Theorem 17.4, p. 200-201.
- The factor q_m: (13.1), p. 161*, gives (C_J/L + eps_L(g)) delta with C_J fixed before L; the reset multiplies by a constant fixed before L (p. 188*-189*);
  the same on the complex ball (p. 215*). So q_m is a power of L_m, not a power of the coupling.
- The printed schedule asks only that this factor be below 1/8 (p. 195*). Alone that gives NO power of a_K when L(j) grows. The extra condition
  (s2) of TC (L(j) large against C_j) is needed and allowed: p. 194 permits "a finite list of additional requirements at each smoothing index", all lower bounds on L.
- Label lists of different depth: settled by the text (common label list, zero coefficients on unused labels, p. 133, p. 189*).
- From L^-1 to L^-2 (TC Lemma 4, needed for 3/2; without it 5/4): I redid the count. All terms of total weight <= 4 vanish by (13.12) and the table on p. 166*; every term
  of weight 5 is odd under inversion about the anchor and cancels against the mirror label; weight 6 gives L^-6 times L^4 anchors. Three fine differences of A_0
  are allowed for J >= 5 (p. 48, p. 107). REF's repairs (average over images; k >= 7 or an error 1/varpi) are right. This is prose about the text's
  families ("mirror average"), the weakest link of the exponent 3/2, but not of the exponent 5/4.

**(b) Read-off 2 (how fast the prescribed kernels of two depths approach each other). The rate IS in the text.**
- (59.3), p. 485*: "all the flat primitives at an overlapping step i -> i-1 differ between cutoffs N' >= N >= i by at most C y_i^C M_{i,N}^{-c}", M_{i,N} = a_i/a_N, in every
  fixed moment norm: the metric and its inverse, A_0, the predictor, the slice inverse (p. 483-485).
- Lemma 59.1 and (59.4), p. 485*-488*: the same for the bulk coefficients of each order in the coupling and for the coupling resets. The proof states the Lipschitz property that
  TC:156 misses: "all step operations ... are continuous with the same fixed moments, with difference bounds polynomial in earlier caps and y_i when changing any of the flat inputs" (p. 488*).
  Orders 1 and 2 of this list have the content of the arrays r_3, r_4, r_2, in another choice of lift.
- Section 59 asks for a slow schedule: stage costs at level i bounded by powers of 1 + s_i, (59.1), p. 483. S* has this: (s3) of TC (TC:39-40) bounds all stage constants and L_m^4 by small powers of bh_m = bbar + b_1 s_m.
- Theorem 9.6, p. 106-109, does the same calculation for the derivative of H, l, A_0, r_3, r_4 in the block-noise coefficient, with contraction mu^2, mu^4.
- Any positive exponent is enough (REF:99; I checked: take a_{m_1} >= bh_K^{3/rho} a_K, only a power of bh_K changes). Left to do: write the recursion for the literal arrays in the path norm
  (moment bounds and exponential bounds interpolate). PAPER Prop. 5.2 with APPENDIX:91-111 now does that, with rate 2-eta; I read it and it agrees with (9.22), (9.25), (9.47).

The six read-offs of TC section 9, after my reading:
| | Status |
|---|---|
| 1 ML1, P1 | outside notes, refereed once there; I read ML1 in full and found no gap in its logic; not redone |
| 2 kernels | rate in the text, see above |
| 3 bounds with E or K set to 0, complex ball | displayed: p. 161*, 185*, 189*, 215* |
| 4 change of kernels at level m_1 | same operations as the reset, p. 187-189*; the coupling does not move because c_d I + l(0)*l(0) = I for both metrics (p. 188*) |
| 5 range, independence, reflection covariance | displayed: p. 340* |
| 6 mirror average | prose; if refused, 5/4 instead of 3/2 |

**(c) Proposition 8 and Lemma 7 (iv). OK.** I redid: the identities (6.2), (6.3); the energy gain; the forest sum; the chessboard bound.
- The one place where a signed gas could hurt is avoided: every term ends in a COMPLETE sum Xi(V') >= 0 of one true density; no signed partial sum is divided by.
- Reflection positivity is used for the BARE Wilson law only, with (23.10), p. 261* (link seams, odd cell side, even number of cells). A unit-scale link reads bare links within 2J_0+12 and private noises
  (p. 340*), so functions of separate tiles are independent given the bare field. The unit-scale law itself is never assumed reflection positive.
- Conditions: d >= (C+1)D_1+1, B >= C d^9, varpi_0^2 >> (log h)^45. The last one forces bbar of order exp(6 x 10^9). Finite, so legitimate; it shows that nothing here can be used numerically.
- Proposition 9 needs C v delta <= log(3/2), not <= 1 (REF:48). Harmless.

**(d) Lemma 6 (filling). OK, with a constant independent of the region.** I redid it.
- Winding numbers are no obstruction: a connection is extended, not a gauge map. Extending from the boundary of a k-cell, k = 2, 3, 4, needs pi_0 = pi_1 = pi_2 = 0 of G only; pi_3 never enters.
- Large holonomy and torus cycles are spread over a mesh of size (c/a)^{1/2}, so the curvature stays <= C a. If the whole torus is bad, the filling is V = 1.
- For G not simply connected the 3-cells fail (monopoles). TC says so (TC:108).
- **This corrects our record**: LIB/prior/gap-o3-continuum-rg-read-opus.md:136, 201 and LIB/gap-crux-skeleton-combined.md:735 recall a pi_3 obstruction to the refilling. For this use there is none.

**(e) The scalar. OK relative to ML1.** The scalars of two DEPTHS are never compared (the text does not control that either, p. 197*). Only periods M and 2M at one bare coupling are compared, for each depth
separately. The difference is e^{-cM}; at finer levels it is smaller still, e^{-cM/a_m}, which beats the site count (M/a_m)^4.

**(f) A box M that grows with K. OK.** Order of choices: schedule and bbar, then the common period threshold (p. 196: one threshold for all levels), then B, then K, then M. All constants are uniform in the period
above the threshold (p. 189*, 196, 215*). N goes to infinity at fixed K and M. The period enters the chain only through e^{-cM}, hence M >= C s_K.

**Errors found (none fatal).**
| Where | What | Consequence |
|---|---|---|
| TC:62-64, Lemma 3 | printed proof wrong: the two readings use different block kernels, because each kernel uses its own current coupling (p. 340*). Found by REF:9-11 | Statement survives by REF Lemma 3' (REF:69-75), which I followed. **And Corollary B does not need it (my remark):** define the depth-K coupling by the composite chain (own rules above m_1, depth-N rules below) ending at h. It exists by the same shooting and is b_1 s_K (1+o(1)) by (16.6), p. 197*. The length bound is used only at such couplings. |
| TC:14-16 | S* depends on D as printed | take eta_j -> 0 (REF:91-92) |
| TC:20 | "every infinite-volume continuum theory of the construction" | only trajectories with a schedule S* (REF:110) |
| TC:156, 179; REF:99; PAPER:151 | "no rate in the text" | wrong, see (b) |

## 2. Question 2: obstructions in our record

- **DRIFT** (LIB/gap-univk-rate-fable.md:169-177; row 1391 = FINISH.md:1482, check row 1392 = FINISH.md:1483) does not hit. DRIFT needs a terminal coordinate whose definition changes with the cutoff by a summable
  but only polynomial amount delta_K. Here levels are counted from the unit scale, the rules near the unit scale are the same for all depths, and the two readings of one density differ by e^{-cM}. The leftover "drift"
  comes from the data and the kernels, both powers of a_K. No first-passage window and no predecessor map occur, and K is compared with every N >= K directly, so nothing has to be summed.
- **Rarity** (LIB/gap-univk-skeleton.md:234 L23, :236 L25, reasons :286-291). TC avoids it honestly, relative to the text.
  In the Sussman-Alpoge account histories with rare large fields are discarded and their share must be small against the true mass on volumes exponential in K. In the November class nothing is discarded: the large
  fields of each step are regrouped exactly (Lemma 11.1, p. 145-148) into local terms K_alpha with a sup bound e^{-c varpi^2}, uniform in depth, period and outside field (p. 138, p. 189*). Rarity is needed only once, at the unit scale,
  for ONE density, and there it is integrated (Lemma 6 + chessboard) with a loss linear in the volume. The extra bare levels (L27, :260) enter only through normalised data at level m_1; the ageing of old terms (L26, :259) is (13.1).
  So the burden is not hidden but moved: it sits in Theorem 7.1 of the text. If that fails, TC falls with it. The check of row 1596 had said that such a bypass is possible (LIB/gap-univk-skeleton-check-astra62.md:15).
- The stop of (A1) in rows 1586 and 1596 (FINISH.md:1677, 1687; LIB/gap-univk-skeleton.md:306-310; check :13, :90) had two reasons. (D3), inputs that the account leaves open, falls away on the November family. **(D1), no method for (A2), stands unchanged.**
- LIB/gap-obstruction-inventory.md: no item applies. I went through all its tables. Nearest: G1 (:30, must fail for weak U(1)): passed, see 3. M1 (:78, a class needs a large-field clause): it has one.

## 3. Question 3: known cases (own exact computations, scripts in this folder)

| Test | Result |
|---|---|
| Free field, 4D, fixed m and M (free4d.py) | D(a)-D(a/2) at mM = 2: -0.2846, -0.0624, -0.0152 for M/a = 8, 16, 32; ratios 4.56, 4.11. Massless without zero mode, after the known 15 log term: ratios 4.55, 4.11. So (a/M)^2, no logarithm |
| 2D Ising above T_c, mass gap known exactly (ising2d.py; formula checked by enumeration on 3x3, 4x4) | at mM = 0.5, 2, 6 ratios 4.29-4.43, 4.06-4.09, 4.015-4.021, 4.004-4.005: a^2 |
| 2D O(N), N = infinity: asymptotically free, gap known, coupling matched exactly at a period M_0 (largeN2d.py) | difference times (M_0/a)^2 at M = 4 M_0: 0.216, 0.463, 0.640, 0.803 for M_0/a = 8...64: a^2 log(1/a). So D < 2 is right and D = 2 is not |
| Frozen Ising spins in a field a^2, Z(R) = 2 cosh(a^2 R^4): the model of the outside note work/outside/canli-two-cutoffs_energy-shift_SHIFT/SHIFT.md:68-71, redone in frozen.py | obeys the inequality of Theorem A with D = 2 (constant at most 11.4). At spacing a the length is X = a^(-1/2) (D_K = 10.0, 2.0, 0.12, 6e-4 at M/X = 0.5, 1, 1.25, 1.5), but the limit is 15 log 2 for every M: two vacua |

- In the first three the difference does not grow with M; in the fourth it does (its lattice length is a^(-3/2), so the ratio in Corollary B is exactly 3/2). So M^4 is a worst case for a gapped theory, but **3/2 is the end of every argument that uses
  only what the model shares with the proof**: positive, reflection positive, local densities that differ by O(a^2) per cell. Arguments that use the gauge field itself are not excluded (SHIFT:136-137). SHIFT (section 6) offers 1 + 4/(4+theta), for example 5/3, if a spectral-gap bound c M^(-theta) is known at ONE spacing. Its key step for the signed gas is not proved (SHIFT:91-94, 134). I read that, no more.
- **Compact U(1):** no false statement. b_1 = 0, so (16.6), p. 195*, cannot be met and there is no trajectory; Lemma 6 fails at 3-cells (pi_1). The hypothesis of Corollary B is false in the Coulomb phase.
- **theta = pi:** the weight is not positive, so Prop. 8 (Xi(V') >= 0) and Lemma 7 (iv) fail at the first line. The comparison might be true there; the length bound is false. No contradiction.
- **Five dimensions:** the coupling b grows by a factor L per step towards the infrared, so a chain that ends at a large bbar starts at bare b -> 0, outside every estimate of the text. Nothing follows.

## 4. Question 4: the use

### 4a. Is Theorem A the hypothesis (A1) of Theorem T (LIB/gap-shrink-box-fable.md:152-163, (A1) at :155; also LIB/cmtev-skeleton-r1.md:93)?
Not literally. It gives all that the proof of Theorem T takes from (A1), if that theorem is read on the November family. Differences:
| | (A1) of row 1332 | Theorem A |
|---|---|---|
| family | Sussman-Alpoge, fixed odd L >= 25, first-passage couplings | November text, growing L_m, schedule S*, exact end point h at period M. Our record has no link between the families (LIB/cmtev-skeleton-r1.md:97) |
| what is compared | cutoff K with its predecessor K-1; errors summed | K with every N >= K at once |
| quantity | both log masses of T_l and T_{Ll} up to one common counterterm | only 16 log Z(M) - log Z(2M), i.e. (A1-min) with q = 2 (LIB/gap-univk-skeleton.md:323). Enough for Steps 3-5 of Theorem T |
| boxes | every l = 2L^m, every K_0 | M in 4B N, C s_K <= M, C M^4 a_K^D <= 1, K >= K_1. Smaller M cost an extra C M^4 e^{-cM} (TC:146). No loss for the consumer: a cold box stays cold when enlarged |
| rate | q^K, 0 < q < 1 | a_K^D, D < 2 (D < 1 with the printed contraction) |
| couplings | all first-passage data, a window of width O(1) | a window of width eps(M), exponentially small. Enough, because one bare trajectory moves by no more than eps(M) when the period grows |
| limits | K first-passage | K fixed, M fixed, then all N >= K, then all periods R >= M |
| group | SU(2) | compact simple, simply connected |
On this family (A0) becomes exact: b_K = b_1 s_K (1+o(1)) (p. 197*). So (A3) (:157) reads c < C_0 (1 + D/4), up to 4.0376, the same number as the GUIDE at :181.
The end consumer has to be the outside one (B_PROOF, REDUCTION) or our S10 (LIB/cmtev-skeleton-r1.md:104) redone on this family, not (KER)/(SEED-FP).

**A third name for the same input, not mentioned in the task file: M2b UV-RATE** (LIB/gap-crux-skeleton-combined.md:729-739, status OPEN; rows 2065, 2070, 2075, 2079, 2081, 2193 = FINISH.md:2150, 2155, 2160, 2164, 2166, 2525).
Our own notes prove it only for sides m above about h^5 (times slowly varying factors), h = L^{K-k_T} = 1/spacing (LIB/gap-adjoint-astra62.md:527; LIB/gap-weak-j-astra62.md:434-437), far outside the useful range m <= h^{1/2},
and leave the fixed side "(J)" open. TC covers C log h <= m <= h^{1/2-}. It does not prove (J), and shows that (J) is not needed: K is compared directly with every N at the same M, with an error floor e^{-cM} that is paid once.
What Corollary B delivers is our entrance S1a (LIB/cmtev-skeleton-r1.md:90), read on the November family.

### 4b. Line X of plan 2583 (LIB/next-plan-2583-astra63.md:79-87, (O) :89-99)
- Theorem A is not X. X compares the joint law of two bands on growing rectangles, in KL; Theorem A compares one number.
- **It makes X unnecessary for the decision.** R and H give for each coupling a cold box of size D <= C e^{rho b}, rho = K_e log 2/log gamma ((14), :452-457). Doubling ((12), :434-438) and enlargement ((11), :429-433) turn this into
  D_b(n) <= C e^{-cn/D}, which is the hypothesis of Corollary B. So a gap follows if **kappa K_e log 2/log gamma < 1 + D/4, i.e. < 3/2** (5/4 with the printed contraction), where (O) has 1 + alpha and :550 had 1 without X.
  I checked these steps by hand. A single level at the physical speed K = 1/kappa with gamma near 2 gives left side near 1, so 3/2 leaves real room.
- **Proposition 8 even gives an X with a small alpha (my own argument, checked by nobody).** Take the block readings at the unit scale. The estimates of Prop. 8 and 9 bound the total variation of the two unit-scale laws by
  C v d^{-D}, v = t L^3, d = 1/a_K. The last block kernel makes the density of any n observed links lie between e^{-Cn} and e^{Cn} for both laws, so KL <= C n v d^{-D}, with n <= C L^3 (1+log t).
  The scaled cost in (X) is then t^{7+o(1)} d^{-D}. It tends to 0 for d = t^{1/alpha} if **alpha < D/7, that is up to 2/7**. Needed besides TC: ML1 on boxes with unequal sides (outside file UNEQUAL.md, not in our folder) and, for the reference, the N = infinity rules.
- So X is worth work only for a proof with alpha > 1/2. The plan's guess is up to 4/3 (:97).
- State of R: open; every proved price grows with the box (LIB/plan-2583-R-astra63-check.md:11; row 2586 = FINISH.md:2694: "no choice satisfies (O)"). So neither X nor TC helps before R does.
- The plan uses the 4 November Lean repository, TC the 15 November text. The submitters call them aligned (work/outside/nov15-readme/README.md). Whether S* can be chosen inside what the Lean theorem states I did not check.

### 4c. The two proposed signs
Own check of the prices (mkrate.py): the Migdal-Kadanoff flow for SU(2) gives size exponents 3.667, 3.689, 3.705 (b = 3, coupling 4 to 10), tending to 3.708; for b = 2 2.731, 2.744, 2.751, tending to 2.773.
| Proposed sign | exponent | ratio to C_0 | needs D > | contraction needed |
|---|---|---|---|---|
| (MK-Phi)_3, LIB/opus56-attempt.md:41, 60-65 (row 2532 = FINISH.md:2640) | 3.708 | 1.378 | 1.510 | the sharpened one (TC Lemma 4) |
| (MK-Phi)_2 (doubtful step by step, :9, :135) | 2.773 | 1.030 | 0.120 | printed one |
| (SHEET), LIB/opus56-exercise-2537.md:86-92 (row 2537 = FINISH.md:2645) | pi | 1.167 | 0.669 | printed one |
**Would they then give the continuum gap? Yes, relative to the list below, for SU(2) on trajectories with schedule S*.** With row 1332 alone the answer was "only with (A1)" (opus56-attempt.md:65; opus56-exercise-2537.md:90-91). What is still missing:
1. The sign itself. No mechanism exists for either. Both notes say so (opus56-attempt.md:131-137; opus56-exercise-2537.md:104-108). Both fail for U(1), so a proof must use the group.
2. For MK: a proof that the flow reaches strong coupling with the stated rate (cited or ARGUED, opus56-attempt.md:47, 55); then doubling, S12 (LIB/cmtev-skeleton-r1.md:106), gives D_b(n) for all n. For SHEET: the posted, unrefereed torus theorem for the 2D O(4) model
   (LIB/opus56-exercise-2537-check-astra63.md:243-256); the bound on D_b(n) is then immediate.
3. The November text; ML1, P1, B1, B2; for b = 3 also the mirror average.
4. For the full target: other groups (S2, :96) and short-distance agreement (S4, :98). By our own proof standard (LIB/cmtev-skeleton-r1.md:49-52) a cited construction is not load-bearing, so even then the result is "relative".

## 5. Question 5: verdict, and what it rests on

**Correct as far as checked; no first false step, except the printed proof of Lemma 3, which is repairable and not needed for Corollary B.**

*Redone by hand or by program:* TC Lemmas 2, 4 (count), 5, 6, 7; Props 8, 9; (5.1); the proof of Corollary B; REF Lemma 3' (followed step by step); order of choices; prices in 4c; the four model tests in 3; the reduction of (O) in 4b.
*Compared with the text:* pages read in full: 1-3, 14-25, 29-48, 85-90, 105-109, 133-148, 156-167, 179-217, 257-269, 340-346, 482-492. Formulas confirmed on page images: 161, 166, 185, 188, 189, 195, 197, 215, 261, 340, 342, 484, 485, 488.
*Read, logic accepted, not redone:* ML1_PROOF (whole), B_PROOF, REDUCTION, PAPER, APPENDIX A and B. *Read only for the use:* SHIFT (I redid its Theorem 4), TWO_ENDS.
*Not checked:* whether the one-step estimates of the text are TRUE (Theorem 7.1, sections 10-15; I read about half of that proof and only compared statements); pages 26-28, 49-84, 91-104, 110-132, 149-155, 168-178, 218-256, 270-339; the outside check programs; UNEQUAL.md (not in our folder); the Lean release.
*Could not settle:* (i) that a step has no operation beyond those listed (ML1's locality, PAPER:228). The pages 133-148 support it: each coefficient "is determined by the recorded local data" (p. 146). (ii) That replacing each family by its mirror average is allowed at every step. The text averages over signed permutations in the same way (p. 143, 186, 190), and I see no conflict, but it is prose.
*Outside opinion:* one web search on 23 December found no erratum to the text (among the hits, seen but not opened: https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf). The outside watch file says the same for that day
(work/outside/canli-sources_watch_WATCH_20261223/WATCH_20261223.md:77). I know of no peer review.

**Where the first error would most likely sit, if there is one:** in Theorem 7.1 of the text (uniform sup bound on K_alpha), then in the mirror average (would cost 3/2 -> 5/4, i.e. 3.365), then in ML1.

## 6. Where the work was already done
| Ingredient | In our record |
|---|---|
| "exponent below (1 + contraction/d) x one loop", 3/2 in 4D | LIB/prior/gap-o3-continuum-rg-read-opus.md:202, 242 (row 1010 = FINISH.md:1101); again LIB/gap-shrink-box-fable.md:157, 181 (row 1332 = FINISH.md:1423) |
| L^-2 by spatial inversion; two-ended recursion; integrated comparison; refilling (all from OpenAI's 2D O(3) paper) | same note :95-96, :116-121, :125-134 |
| the two leaves, with this split | LIB/gap-crux-skeleton-combined.md:729-739 (M2b), 760-769 (M3-A), row 2048 = FINISH.md:2133 |
| prices 3.708 and pi | rows 2532, 2537, see 4c |
| marked NONE or OPEN there, supplied by TC | difference contraction in 4D (:200, :242), gauge refilling (:136, :201), hence M2b on the November family |
TC itself credits the 2D papers (TC:4-7), and PAPER:9-13 credits Sussman and Alpoge's three-dimensional Theorem BM ("one cutoff decides").

## 7. What I would change in the record
- File TC as "M2b / (A1-min) proved on the November family, relative to the November text, unchecked outside"; delete the pi_3 worry; cite p. 483-488 for read-off 2.
- Replace 1 + alpha in (O) by max(1 + alpha, 3/2). Do not spend a round on X unless it aims at alpha > 1/2.
- Keep the one open premise in its weakest form: at ONE large K, for the couplings b_K(M;h), |h - bbar| <= eps(M), a cold cube of side <= e^{sigma b} with sigma < 4.0376 (3.365 without the mirror average). That is IR-LOSSY. Nothing in TC bears on it (TC:150).
