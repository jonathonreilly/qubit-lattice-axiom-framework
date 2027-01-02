# Referee 3: report on attack.md

File refereed: attack.md, 965 lines, sha1 e645c1c2cbb7fa9d65ada9d8de11b1987796db60. It is unchanged at the end of my work.
Marks: [D] checked by my own derivation, [C] by my own computation, [R] by reading only.
My files are all in work/ref3/ (the folders dl_* hold downloaded papers of others, for checking only). Nothing else was changed. (One temporary text file went to /tmp by mistake and is removed.)

## (a) Verdict per item

**1. Section 8.2 (F4), 8.3, 8.4 to 8.6 for both sectors, part (c), 8.7 (d): HOLDS.** [D]
- (F4) for H_-: psi = e^{(beta/2)V} P_0 is gauge invariant and C-odd, <psi,T psi> = c_{1/2}^y c_0^{3n^2y-y}|P_0|^2, |psi|^2 <= e^{6 beta n^2 y}|P_0|^2, and
  c_{1/2} > 0. For H_+: Z^{12} >= e^{-12 beta n^2 xy} because a torus has 6 n^2 xy plaquettes of cost at most 2.
- Lemma Z: the average over the sign fields leaves only B empty or B everything, because the dual graph of the base is connected. With the loop, only B = interior or exterior.
  G_- = int w prod sinh J_b >= 0 also follows from the trace, so replacing G_+ by Z^{12} is allowed. mu_- <= t^M mu_+ follows by the root limit.
- (F1)-(F3), W1, W2 and Step 5 of W3 use only: G_sigma(x,y) is a positive trace in x at fixed y, it is symmetric, and log G_sigma/(xy) is bounded below. All three hold in each
  sector, so 8.4 to 8.6 do work for both. Recomputed [C]: 4.2077 <= 4.21, 17.71 <= 18, 4.1525 <= 4.2.
- (c): kappa(M) <= (4.2/18) e^{-(1-eps) omega_n (M-1)} in each sector and both kappa >= 0, so the difference is at most 0.2334 e^{...} <= (1/4) e^{...}. sigma >= log(1/t) follows.
- (d): the trace norm bound rho_k, the 2|F| rho_k estimate, the Cauchy argument, the case split for "in any manner" (it needs x >= 2a, true in the limit), clustering with constant
  |F||H|, F^ commuting with C up to a gauge transformation, and the spectral statement on the reconstructed operator: all follow. Reflection positivity is claimed only
  along even sides, which is right.
- The remark after Lemma Z ("far below the true tension") is right for every n >= 2 [C, r3_cool.c]: cooling finds configurations with both twists of action 6.674 (n = 2), 9.075 (n = 3)
  and 9.473 (n = 4), below 2n^2 = 8, 18, 32.

**2. "SU(N)" in 8.8: HOLDS AFTER CORRECTION (small). Corollary W4: HOLDS.** [D, numbers C]
- Correct: the two symmetries of Z^j, positivity, |w^(chi)| <= (1 - e^{-2 beta n^2}) w^(1), N^2 orbits over stabiliser Z_N, omega_{N,n}, cancellation of N.
- Not correct as written: part (a) for N >= 3. After averaging over Z_N the exterior can carry any of the N characters. chi = 1 outside gives t^A, chi inverse to the loop gives t^{xy-A},
  and the other N - 2 choices are nontrivial inside and outside and give t^{xy} each. So on a torus the bound is t^A + t^{xy-A} + (N-2) t^{xy}. The infinite-volume bound t^A is unaffected.
- W4: log(40/18) = .7985; factor (1/40)/s_oo(3n;6n) = 2.56 (n = 2) to 14.8 (large n). It needs K n_j >= 3, true for large j.
- The statement on other simple groups (Borel, Friedman, Morgan) agrees with what I remember; neither of us looked it up.

**3. Section 2.9, 7c first item, strictness, "For Theta": the mathematics HOLDS** [D], **the credit FAILS** [R], see (d) 1.
- Facts (i) to (iv) are right. I went through the proofs of rows 2080, 2431, 2463 (Theorem 36) and section 9 to see which properties they use: only a counting trace in every frame, symmetry, weights in [0,1] and a top weight 1.
- 7c: the claim and its proof are right (f(.,B) is positive definite on F_2^3, and the planes through axes 1, 2, 3 are all six). The last sentence is slightly too wide, see (c) 6.
- Strictness: s <= .01005, <= .00503, s^{4/3} <= .00088, l <= .0014, converse .01105 > .011, liminf s >= 7 and (1/2) log 8 = 1.04: right.

**4. Section 8.9: the one-loop part HOLDS [D, C]. The Monte Carlo table is CONFIRMED where I tested it [C]. Consequences 1 to 3 hold at the level ARGUED, after small corrections.
"Not monotone" is right at the level GUIDE; the last sentence of that paragraph (L846-847) does not follow from the data printed there.**
- *One loop, own derivation.* Each of the n_2 links of direction 2 turns by d theta/n_2, so the cost is n_2 beta (1 - cos(d theta/n_2)) = beta (d theta)^2/(2 n_2). Two charged colours with two physical polarisations give
  V = 2 sum_k int log(...). |V''(pi/2)| = 1.71435, .37243, .09189, .03069 for n_2 = 1 to 4, and n_2^3 |V''| -> 4/3. The twist gives theta(x_1 + n_1) = pi - theta(x_1). Hence the mass formula and the thresholds
  2.3994, 3.6401 and 2.7207 times beta^{1/2}. All bracketed masses and the last column come out if the left side is read as 4 sinh^2(m/2), see (c) 8.
- *Own Monte Carlo* (r3_mc.c: heat bath and overrelaxation; written and tested before I opened wide_mc.c). Tests: plaquettes .62998(11) on 12^4 at beta = 2.4 and .56937(21) on 8^4 at 2.2, as in the literature.

| run (base) | quantity | mine | attack.md |
|---|---|---|---|
| beta = 4, n_2 = 1, n_1 = 4 (24 x 12) | mass at distance 1; m_2 | .2827(6); .00260(1) | .287(9); .0026 |
| beta = 4, n_2 = 1, n_1 = 6 (24 x 12), hot start | mass at distance 1, plateau; m_2 | .0131, .0125; .2694 | .0130(2); .270 |
| the same, base 48 x 24, hot start | mass at distance 1, plateau | .0065, .0063 | .0065 |
| square n = 4, beta = 2.2 (24 x 12) | n m at distance 1; plateau | 3.891(14); 3.82(3) | 3.89(8) |
| square n = 4, beta = 2.3 (24 x 12) | n m at distance 1; plateau | 2.915(8); 2.84(2) | 2.99(6) |
| square n = 4, beta = 2.4 (24 x 12) | n m at distance 1; plateau | 2.506(6); 2.39(2) | 2.47(4) |
| square n = 4, beta = 2.5 (24 x 12) | n m at distance 1; plateau | 2.531(6); 2.46(2) | 2.50(6) |
| square n = 4, beta = 2.7 (24 x 12) | n m at distance 1; plateau | 2.770(9); 2.66(2) | 2.82(7) |
| square n = 4, beta = 2.7 (16 x 8) | n m, plateau | 2.66(2) | - |
| square n = 6, beta = 2.7 (24 x 12) | n m at distance 3; 4 | 2.65(2); 2.63(2) | - |
| square n = 8, beta = 2.7 (32 x 16) | n m at distance 3 and 4; 5 and 6 | 2.50(2); 2.45(3) | - |

- *The wall is real.* The author starts from the flat twisted vacuum, I start hot; both end in the wall state. In the author's three bases m (T W)^{1/2} = .221 each time: a free massless mode. One loop predicts the
  size of these masses without a parameter: m = (K T W)^{-1/2}, K = sigma_w n_1^2/pi^2, sigma_w = 6.57 (beta = 4, n_2 = 1), gives .0120, .0060, .0043 against .0130, .0065, .0046.
- *Massless or locked.* Pinning to the lattice is relevant for sigma_w > pi/2. So, by the one-loop tension, for n_2 <= 2 at beta = 4 the wall is locked in an infinite base, with 2 n_1 coexisting states, but one does not see it on bases up to 48;
  for n_2 >= 3 it is massless. Both cases of the text occur. Between the one-loop line and the wall phase there is a narrow strip that still has a gap (Kosterlitz-Thouless).
- *Consequences.* 1: follows (ARGUED), but the sentence on square fibres uses the formula outside its geometry. 2: follows (ARGUED). 3: follows, slope 5.4/g instead of 1/g.
- *Not monotone.* The n = 4 row is confirmed from beta = 2.2 to 2.7, fall and rise (distance 1 lies 2 to 5 percent above the plateau). But this table varies beta at fixed n. At fixed beta it compares only n = 3 and 4, and there n m rises or stays: 2.47 to 2.50, 2.33 to 2.47, 2.35 to 2.99, 2.71 to 3.89. So "therefore false for SU(2) itself"
  is not shown by it. My runs at fixed beta = 2.7, on bases 4n x 2n, do show it: n m = 2.66(2), 2.63(2), 2.50(2) for n = 4, 6, 8 (effective masses, so upper bounds), while the tree value rises: 2.99, 3.07, 3.10.
  This is numerical evidence for the state seen by the loop, at one beta. It is not a proof. The fall "by about a fifth" in L847 refers to fixed n.

**5. Section 0 and section 11: the conditions, ranges and conclusions are quoted correctly, HOLDS AFTER CORRECTION of one sentence; the credits need the changes in (d).** [R, numbers C]
- (E0) row 2080, D >= 3, 1/100, factor 70: correct. (E1) row 2431, Theorem OF, D >= 3, 1/100: correct. (E2) critic141 section 2, first row: M >= 64, excited sum 1/50, rate .055/M, every integer cube of side >= 2M: correct.
  (E3) Theorem 36, (306), (307): 2D <= 1/18 at r = 2, T above a numerical constant (the source gives no value): correct. (E4) 1/84.8 at r = 3/2 and 1/16.83 at r = 2 recomputed: correct.
- Guide sizes recomputed with my own script: 6.61, 4.51, 3.97, 3.84 and 3.54 (3.45 at 1/85). They agree with the last column.
- "on all larger cubes" (L24): for (E0) to (E2) this is true, by row 2245 section 1 (every integer side from D on), which is not cited. For (E3) and (E4) the sources give a gap only from a larger fixed multiple of the box on
  (Theorem E: Phi(96u)). See (c) 3.
- "r <= 1/122" (L912): not printed in either note. It is the author's combination of critic142 (1), second bound, with the first row of critic141. It is right (1/121.6). r <= 1/299 is right.
- Section 11, items 1 to 4: they agree with the sources, and the objection to the first bound of critic142 (L457) is right (14/3 instead of 4). Item 2 checks something that was already checked, see (d) 1. Item 5 reports the scope of row
  2453 fairly, the gap in (2406) being for states without flux along the long circle; the source says so itself. "Lemma 1099" is Corollary 1099 there. Item 6: correct.
- Misumi (arXiv:2612.00849): described correctly. The paper takes the limit of open rectangles and says that it need not be the limit for other boundary conditions, so (c) and (d) of Theorem W are not in it.

**6. Prior occurrences.** [R; a text search, not a guarantee]
- (i) Claim 7c: the general inequality is not on file as far as I found. The case of admissible, axis-symmetric combinations is row 731, Proposition CL, which even lists them all (Z, the sum over all twists, Theta).
- (ii) The shape condition n_1/n_2 ~ 1/g for unequal circles: not found in record/, _astra-thread/ or on the web, so "left as mine" stands. But the mechanism is known, and so is the same condition with N in place of n_1/n_2, for
  SU(N) on R^2 x T^2 with equal sides (arXiv:2505.07467, section 3.1; earlier hep-th/0204037). This is not cited, see (d) 9.
- (iii) Theorem W (c), (d): no earlier form found. Row 2453 excludes flux along the long circle explicitly (section 659).

## (b) First step that does not follow, in file order

1. **Statement:** L23-24, "on all larger cubes", for (E3) and (E4). The cited theorems do not give it. No weight.
2. **Mathematics:** L533-534, "So a doubling scheme in all four directions always contains the untwisted box, at maximal weight." The claim before it is about ONE combination that is positive in all four frames. Theorem N of the
   same file doubles in all four directions with a maximum over four traces, each positive in one frame only. No weight.
3. **Formula:** L780-784, the loop bound of Theorem W (a) for SU(N), N >= 3, on a finite base: the term (N-2) t^{xy} is missing. No weight.
4. **Inference from evidence:** L846-847, "is therefore false for SU(2) itself". The conclusion is supported by my runs, not by the table it is drawn from. No weight for any theorem.

I found no step that fails in the proofs of Theorem W (a) to (d) for SU(2), Corollary W4, section 2.9, the claim of 7c and the strictness paragraph of section 9. The most serious fault in my scope is not a step but a credit:
Theta (2.9) is W_kappa of row 731, on file and checked since November, with its contraction in row 2281 and its one-box gap criterion in row 2432, Theorem 3 (c).

## (c) Corrections (line numbers of attack.md, with the exact replacement)

1. **L17**, table, third and fourth cells. Replace "criterion and dichotomy: row 737. A better trace: critic141.md (2.9 below)" by
   "criterion and dichotomy: row 737. The better trace Theta of 2.9, with its contraction (1/100, factor 70) and the neutral gap: rows 731/732 (there W_kappa) and 2281 section 6.2 (checked by 2297)".
   Replace "the direct contraction inequality; the bounds on all 63 ratios" by "the contraction for the traces N_j themselves; the bounds on all 63 ratios".
2. **L19**, table. Replace "special case in critic141.md, section 5" by "row 731, Proposition CL (the three axis-symmetric traces); critic141.md, section 5 (planes through one axis)", and
   "the general statement" by "the statement without assuming axis symmetry".
3. **L23-24.** Replace "Any one of these, at one box, gives a gap (for Theta: a gap on electrically neutral states) at that coupling, on all larger cubes, of order 1/(size of the box)." by
   "Any one of these, at one box, gives a gap (for Theta: on electrically neutral states) at that coupling, of order 1/(size of the box), on every cube of integer side at least a fixed multiple of the box:
   the largest side of the box itself for (E0) to (E2) (row 2245 section 1; critic141), a larger fixed multiple for (E3) and (E4) (96u for (E4)). For Theta, (E0) is row 2281 section 6.2 and row 2432, Theorem 3 (c)."
4. **L189.** Replace the heading by "### 2.9 A better symmetric trace (not mine: W_kappa of row 731, later critic141, section 1; checked by hand)", and add after L197:
   "This is W_kappa, the 'kappa' or 'Pfaffian' trace of the record: rows 731/732 (gap-flux-exercise.md, C5, 8.3, 8.4: Lemma W is (i) to (iii), Theorem S-w the propagation from one box), 737, 1161, 2281 section 6.2
   (the contraction below, word for word), 2432 section 5, and Lean (Stage0 kappaWeight). In the continuum: Aharony, Seiberg, Tachikawa, arXiv:1305.0318, section 6.2."
5. **L437-442.** Replace "the trace Theta of 2.9 with its positivity in every frame, a one-box criterion for it, and a neutral criterion" by "a one-box criterion for the trace Theta of 2.9 (the trace itself is row 731), and a
   neutral criterion". Replace "Row 731: crossing X16, Theorem EV-L, and doubling laws for other ensembles." by "Row 731 (checked by 732): crossing X16, Theorem EV-L, Lemma W and Theorem S-w: Theta = W_kappa and a gap on
   every cube of side at least 2N from S_kappa(N;(2N)^3) < 1/5041. Row 2281 section 6.2 (checked by 2297): Phi_kappa(2x) <= 70 Phi_kappa(x)^2 for Phi_kappa <= 1/100."
6. **L533-534.** Replace "So a doubling scheme in all four directions always contains the untwisted box, at maximal weight." by "So a doubling scheme that runs in all four directions on one such combination contains the
   untwisted box, at maximal weight." Add at the end of the bracket: "Row 731, Proposition CL: the only admissible combinations symmetric in the axes are Z, the sum over all 64 twists, and Theta."
7. **L780-784** (SU(N)). After "for chi != 1." insert: "For the loop the exterior may carry any of the N characters, so on a torus |<W>_{x,y}| <= t^A + t^{xy-A} + (N-2) t^{xy}; the limit bound t^A is unchanged."
   Also state that (b) and (c) hold for each chi != 1 with its own sigma_chi, and that in 8.7 the bound becomes rho_k = 4.2 s_k + 1.2 (N-1) t^{2 D_k^2}.
8. **L811-812.** "its lowest mass is given by m^2 = ..." should read "its lowest mass m is given by 4 sinh^2(m/2) = 4 sin^2(pi/(2 n_1)) - |V''(pi/2)| n_2/beta" (this is what the table uses).
9. **L815-816.** Replace "In both cases there is no unique vacuum with a gap." by "In both cases there is no unique vacuum with a gap. (Next to the line there is a narrow strip in which the position of the wall is still
   disordered and a small gap survives; the transition is of Kosterlitz-Thouless type.)"
10. **L818-819.** Replace "stays positive with a wall" by "stays positive when the wall is locked (for a massless wall it falls like a very small power of the base size, about -1/(2 pi K) with K near 22 at beta = 4, n_1 = 6)".
    Replace "one code, no independent check" by "checked at beta = 4, n_2 = 1, n_1 = 4 and 6, and for the square fibre n = 4 at beta = 2.2 to 2.7, by referee 3 with an independent code (work/ref3/r3_mc.c)".
11. **L830.** The sentence is right and can be made quantitative: "they agree with (K T W)^{-1/2}, the value for a free massless wall on a T x W base, K = sigma_w n_1^2/pi^2 with sigma_w the one-loop wall tension
    (6.57 at beta = 4, n_2 = 1), within about 10 percent for n_1 >= 6, without a free parameter (work/ref3/r3_wall.py)."
12. **L834.** Replace "Square fibres are stable at one loop: the condition is beta > .37 for n = 2 and beta > .14 for large n." by "The same formula would make square fibres unstable only for beta < .37 (n = 2) or beta < .14 (large n).
    It is derived for n_1 much larger than n_2, so for square fibres this is an estimate; the Monte Carlo below shows no instability." Add "(ARGUED)" after "1." and "2.".
13. **L838.** Replace "slope about 1/g(n_2)" by "slope about 5.4/g(n_2) (beta = 4/g^2)".
14. **L846-847 (and L20).** Replace "it first falls by about a fifth and only then rises" by "at fixed n it first falls by about a fifth as beta decreases, and only then rises". Replace the last sentence by "At fixed beta = 2.7, on bases
    4n x 2n, referee 3 finds n m = 2.66(2), 2.63(2) and 2.50(2) for n = 4, 6 and 8, with tree values 2.99, 3.07 and 3.10. So an inequality that carries a lower bound on n m(n) from n to 2n without loss is contradicted by
    these numbers (GUIDE, for the state seen by the loop)." In L20, fourth cell, write "ARGUED (one loop, Monte Carlo); second statement GUIDE".
15. **L849-851 (and L20).** After "a short direction deconfines (Borgs and Seiler, CMP 91 (1983) 329)," insert: "the loss of the twisted vacuum when the one-loop self-energy of the lowest mode exceeds its tree mass is known as its
    tachyonic instability (Guralnik, Helling, Landsteiner, Lopez, hep-th/0204037); on R^2 x T^2 with equal sides and a small flux it sets in at N of order 1/g, with N in the role of n_1/n_2 (Hayashi, Tanizaki, Unsal,
    arXiv:2505.07467, section 3.1, eq. (3.2); Guvendik, arXiv:2411.12838);". Replace "Monte Carlo results on the string tension and the gap against the torus size" by "Monte Carlo results on the string tension against the torus
    size": the abstract does not mention a gap, and in the text, seen in part through a fetch tool, I found none. In L20, fifth cell, replace "the physics is known in general terms" by "the mechanism (tachyonic instability of the
    twisted vacuum), and for SU(N) with equal sides the condition N ~ 1/g, are known".
16. **L912-913 (and L18).** Replace "allow r <= 1/122" by "allow r <= 1/122 (my combination of the second bound of critic142 (1) with the first row of critic141's table; printed there: 1/358 for M >= 64 in orientation141,
    1/108 for M >= 1024 in critic142)". Replace "What stays with Proposition 10 is every D >= 3, and one page." by "By 2.9, Theorem OF applied to log Theta is also a last-fold criterion with a neutral conclusion for every D >= 3, and
    its constant 1/100 is better. What stays with Proposition 10 is the condition on the traces N_j themselves, and one page." In L18, last cell, write "validity of Theorem E for every size from u >= 2; the form of Proposition 10 with
    the N_j".
17. **L937.** Add: "(This is Lemma W of row 731, already checked by row 732.)"

## (d) Overclaims and missing credits

1. **Theta (2.9) is not from critic141. It has been on file since row 731 (November), under the name W_kappa.** [R, compared line by line]
   - `record/library/gap-flux-exercise.md` L159-163 (C5), L465-494 (Proposition CL), L497-513: "W_kappa = (1/8) sum over all 64 twists of (-1)^{Pf(k)} Z^k". Lemma W there is (i) to (iii) of 2.9. Theorem S-w
     propagates a bound S_kappa(N;(2N)^3) < 1/5041 from one box to every cube of side at least 2N, and Corollary EV gives the infinite-volume clustering. Row 732 checked all of it (HOLDS).
   - `record/library/cmtej-neutralprop.md` L150-175 (row 2281, section 6.2; checked by row 2297): "Phi_kappa(2x) <= 70 Phi_kappa(x)^2 on the sublevel Phi_kappa <= 1/100", with the top eigenvalue lambda_0 and the gap. This is
     the sentence of attack.md L200-201, with the same constants. attack.md L454-456 cites section 9 of the same note and misses section 6.2.
   - `record/library/cmtew-crux-carbon.md` L315-349 (row 2432, Theorem 3 (c)): Phi_{kappa,2}(D) <= 1/100 at one D >= 3 gives, on every cube of integer side X >= D, a simple neutral vacuum and a neutral gap of at least
     log(10/7)/(2D). Checked (cmtew-crux-carbon-check.md L39, L100). This is (E0) for F = log Theta as section 0
     states it (written there for a family of cutoffs; the argument is at one coupling).
   - `record/lean/gapchain/GapChain/Stage3.lean` L5926, theorem `rectangularTorusData`: `kappaWeight` is a positive counting trace on every box with sides at least 3, with the periodic top on cubes (read, not compiled by me).
   - Also rows 737, 1161/1162, 1657, 1658, 1667. A text search finds the trace in about 90 files under record/.
   So the credits in L17, L19, L189, L437-438 and L937 are wrong, and L441 lists row 731 without seeing that its "other ensembles" are this trace. The mathematics is not affected. It also lowers the value of
   Theorem N: a one-box condition that gives a neutral gap was on file in November (row 731, 1/5041 on the excited sum), and with the constants of 2.9 since rows 2281 (6 December) and 2432 (11 December), before critic141.
2. Section 7c, first item: the general inequality is not on file as far as I found. Row 731, Proposition CL, contains it for axis-symmetric admissible traces (it lists all three), so "special case in critic141" is
   incomplete.
3. L24 "on all larger cubes": true for (E0) to (E2), but the reason is row 2245 section 1 (all integer sides), not cited. For (E3), (E4) the theorems speak only about cubes from a larger fixed multiple on.
4. L834 "Square fibres are stable at one loop": the formula is used outside the geometry it was derived for.
5. L847 "therefore false for SU(2) itself" is stated as a fact in a paragraph labelled GUIDE, and the printed table does not show it (see (a) 4). L20 gives it the status ARGUED; it is GUIDE.
6. L851: the paper of Bergner, Gonzalez-Arroyo and Soler is credited with results on the gap. Its abstract speaks only of the string tension.
7. L912: "allow r <= 1/122" is the author's own (correct) combination of critic142 (1) with critic141's first row. The notes state 1/358 and 1/108.
8. L18 and L913 count "every D >= 3" as what is left of Proposition 10. By the file's own 2.9, Theorem OF (row 2431, D >= 3) holds for log Theta with the constant 1/100, so this is not special to Proposition 10.
   L937: critic141 section 1 is called an unchecked result; its identity and the domination are Lemma W of row 731, checked by row 732.
9. **Missing credit in 8.9: the mechanism has a name and a literature.** [R, passages read in the extracted text of 2505.07467 and 1311.3465] "Tachyonic instability" of the twisted vacuum: Guralnik, Helling, Landsteiner, Lopez,
   hep-th/0204037. Hayashi, Tanizaki, Unsal, arXiv:2505.07467, section 3.1, state it for the geometry of Theorem W, R^2 x T^2 with equal sides: m^2 = (2 pi/(N L))^2 (|l|^2 - # g^2 N^2/|q l|^2), so for minimal flux the vacuum is lost
   at N of order 1/g. This has the form of the formula in 8.9, with N in place of n_1/n_2 up to a constant. Also Guvendik, arXiv:2411.12838 (R^2 x T^2); Garcia Perez, Gonzalez-Arroyo, Okawa, arXiv:1311.3465, section 4; Chamizo, Gonzalez-Arroyo, arXiv:1610.07972.
   None of these is cited in attack.md, record/ or _astra-thread/. I found no source with the condition for unequal sides, or for SU(2), so that part of "left as mine" stands after my search. Nearest for unequal sides:
   Yamazaki and Yonekura, arXiv:1704.05852, put the twist on circles with L_B << L_C, expect confinement "as long as their ratios are kept finite", and mention the W-boson corrections only in a footnote as not computed;
   Chernodub, Goy, Molochkov, arXiv:1811.01550 (T^2 x R^2, unequal lengths, no twist).
10. The non-monotone behaviour is visible in published data for the cubic torus with twist (1,1,1): from Fig. 1 of hep-lat/9312066 I read E_1 L = about 4.0 to 3.9 for L up to 0.5 fm (tree value 4.14 on that lattice,
    sqrt(2) pi in the continuum), 4.1 at 0.6 fm and above 5 at 0.9 fm. (Read off a figure; the authors do not comment on it.)
11. Theorem W: Misumi's vacuum is the limit of open rectangles, and the paper says that it need not be the limit for other boundary conditions. This supports the claim that (d) is new; it should be said. The scope
    paragraph of row 2453 section 659 says that the flux sector along the long circle is not covered, which supports the claim for H_-. I found no earlier form of (c) or (d) in record/, _astra-thread/ or on the web.
12. Optional: row 2453, sections 746 to 800 (Theorems 1285, 1311, labelled PROVED there, no check found), claims a local gap on small equal compact pairs WITHOUT a twist. A reader of 8 and 8.9 would want to know.

## (e) What I did not check

- Sections 2 to 4 (except 2.9) and the older cores of 8 to 10, by instruction. Section 10 only for its quotations.
- In the table of 8.9: the rows beta = 8 and n_2 = 2 and the columns n_1 = 3, 5, 7, 8, 10 only against the one-loop and wall formulas, not by simulation. Of the square fibres only n = 4 at beta = 2.2 to 2.7 and n = 6 and 8 at 2.7.
  The bases are finite (up to 48 x 24), there is no continuum limit, and I made no one-loop calculation for square fibres.
- Theorem 36 and critic141 section 2: statements and constants compared, the proofs not re-derived in full; critic141 section 3 not at all. The input (2396)/(2406) of row 2453: not checked, as the author says too.
- Borel, Friedman, Morgan: not looked up. Web papers other than Misumi's: through a fetch tool or their abstracts, not read line by line.
- Two of my batches were cut: the first by a time limit (n_1 = 6 on 24 x 12 has 24 of 50 planned blocks), the second by me after its fourth line (the runs that mattered were then done in two more batches). Every number quoted comes from a run whose data file is in work/ref3/out/ or work/ref3/t_*.txt.

End of report. attack.md after my work: sha1 e645c1c2cbb7fa9d65ada9d8de11b1987796db60, 965 lines (checked). No process of mine is running; the compiled binaries are deleted.
