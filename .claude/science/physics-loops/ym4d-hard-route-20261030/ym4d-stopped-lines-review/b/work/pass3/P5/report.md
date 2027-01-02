# P5 · Two-copy comparison (138), and its uses (419) and (459)

Reader's own notes. Read by hand; nothing from the release was run and no numerical check was made.
"T56" = record/ym4d-method-transfer-astra63/transfer.md (54,255 lines). "SA" = work/pass3/sa-release/NAME.lean.
Everything below is conditional on the *statements* (`def ... : Prop`) of the unrefereed SA release, as T56 itself says (L3179).

STATUS: finished. **Verdict: NO GAP FOUND.** Two full passes over (a)-(f), the central passage L3177-3280 a third time.
"How sure" is my own judgement about the hand argument given the SA statements, not about SA.

## 0. Preparations: X.2 (L3177-3205), VI.1, (67), (71)

Claimed: (137), L3201: P_{j+1} B_j P_j = B_j P_j a.s.; for gauge invariant tests the reversed step is a gas mean followed by the law (136), L3193.
Needed and checked:
- Reversed kernel = `caseMean` for bounded measurable tests: SA `MeansGivenAStateAreMeansOverItsCases` 10-31. Same quantifiers as used.
- `caseMean` = gas mean for tests with `IsGaugeInvariantCase`: SA `CaseMeanIsAMeanOfTheGas` 9-25, `FunctionsOfTheCases` 10-19. The invariance is asked only for
  gauges equal to one at base points and block centres, so a test averaged over all vertex gauges qualifies, and so do readings and bond scores.
- (137): the joint law is invariant under (upper gauge g, its block-constant lift): SA `ImageStateKeepsTheGaugeProof` 40-88, 211-236, 237-367, 516-565; the bottom
  labels are trivial, SA `TowerAtTheParameters` 28-38; then invariance of the conditional mean for each fixed g a.s., and Fubini.
- Quantifiers: each step statement reads "exists rate ceiling, for all tables, exists floor". Minimum of ceilings and maximum of floors is right.
- (67) L2021 against SA `FlowOfTheNumbers` 7-16, `RecordCutoffs` 53-106, `RunAboveTheFloor`: holds. (71) L2061 against the price in SA
  `EffectiveDensityOfAStep` 197-210: holds.
Holds. Sure.

## (a) Coupling of the gas (L3235-3253, (139) L3229, (140) L3243)

Claimed: outside an event of probability C exp(-c (log m)^2) all spins with distinguished site in U^{+w/2} agree in the two systems.

Needed: (i) common spins and common reference measures; (ii) an occupation bound for every exterior; (iii) (139); (iv) the one-spin comparison (140);
(v) a contraction whose constant does not see m^4.
- (i) SA `TwoGroundsShareAGas` 9-18 (16 frameReach <= N, core box N - frameReach - 1), `SharedGasOfTwoGrounds` 20-37 (`map_vacant`, `farApart_iff`,
  `measurePreserving`), `ClassesOfTwoGrounds` 15-30 (on one torus and centre: literally equal supports and records), `GroundsOfAgreeingStates` 9-22
  (no loss of radius; needs hull states and nonzero factors, both true for live states). Radius budget: 3w/4 + w/8 + O(R+1) <= w. Core box w/8 - O(R) > l.
- (ii) SA `ColumnsOfTheGas` 21-23, 39-45: every admissible ground, every `off`, every admissible exterior.
- (iii) SA `ClassesAreCountedAtTheParameters` 9-16 is (139) with a = T.rt, b = 8 T.gasRate; `spinActivity` is `clusterWeight`
  (SA `PartsOfTheGasAreColdMeansProof` 1180-1182).
- (iv) If no other pair within 12 l differs: conflicts only come from centres within 2l + O(R+1), so the insertion constraint is the same. The log weight is a sum of block
  activities (SA `SumOfTheDensities` 10-14). Blocks within 4 l of p_i: compare across systems, agreement radius >= l. Other blocks: compare before/after insertion
  inside one system, agreement radius >= 3l - O(1). SA `LocalityOfTheDensities` 44-47 gives |log ratio difference| <= eta = C m^4 e^{-cl}. The vacant value is an atom of
  mass one in both reference measures, hence total variation <= C z_i eta.
- (v) One update: E M_i(t+1) - E M_i(t) = (E q_i(t) - E M_i(t))/P with P the number of pairs, so time averages of mismatch and of update mismatch differ by <= P/s.
  Marginals stay exact. With D = sup d_i/z_i: D(inner) <= 2(25 l)^4 e^{-bX} D(outer) + C m^4 e^{-cl}. About w/(48 l) iterations fit between 3w/4 - 20 l and w/2.
- Constants when m is exponentially large in X: by (67) log m <= C X, so l = O(X^2) and (25 l)^4 e^{-bX} is small for large X, whatever m is. The factor m^4 appears only
  as m^4 e^{-cl} (l >= (log m)^2 beats it), as m^4 e^{-bX-2al} (same), and as the sum over sites times m^4 e^{-cl} + e^{-cw/l}. The bound m^4 e^{-bX} << 1 is
  never used. Good, because it would be false in general.
- Exponents: m >= c X^{1/32} gives X^{1/80} <= C m^{2/5}; w/l >= c m^{1/10}. R = X^{1/100} = o(l).
- Cross-check: T56 L4451-4475 proves the same gas step in another way, with `kernel_le` and `column_le` (SA `ColumnsOfTheGas` 28-34), where (1+l)^4 e^{-bX} need not be
  small. I went through it: interior pairs contract with e^{-6cX} <= 1/2, noninterior pairs are >= 0.39 w away from Y. It gives the same result.
Holds. Very sure.

## (b) Conditioning on "no large cores" (L3235)

Claimed: cost at most 2 m^4 e^{-bX-2al} per law, and the conditioned law is again a gas of the same kind.
Needed: `off` may be an arbitrary set of spins. SA `GasOfASetting` 215-216 gives an off spin the Dirac mass at vacant, 245-246 defines the law, `ColumnsOfTheGas` 43 has
"for all off". The set {core diameter > l} depends on the spin only, so it is the same in all copies. Union bound with (139): m^4 e^{-bX-2al}. The all-vacant
configuration has positive weight, so the conditioning is legitimate.
Holds. Very sure.

## (c) Continuous part (L3256-3260)

Claimed: for a matched pair of spin configurations the laws of the free coordinates near U differ by poly(m,X) e^{-cw} in total variation.
Needed: hypotheses of SA `TwoLawsOnACommonPart` 7-31. Numbers:
- m_* = X lam/8: SA `ConvexMeasureOfASetting` 24; floor 2 m_* = X lam/4 is `hessian_ge` in `SettingsOfAStep` 110-120; standing constraint sum K(e^{2 kappa d}-1) <= m_* with kappa = T.rt;
  A = `offDiagonalBound`; C_1 = C X (`firstDeriv_le`); c_aux = 2 m_* meets "2 m <= c" (L17); oscillation 2; rho = T.threshold/64.
- The test only has to be measurable with bounded oscillation (L20-22); no Lipschitz condition. So arbitrary measurable sets are allowed.
- B = 2 C X everywhere and e^{-cw} within w/10 of U: SA `GradientsOfTwoSettings` 13-31 with full agreement (frames included) in boxes of radius w/30.
- Distance on two copies: hypothesis L14 asks d_0 = d on the images in *both* systems, also between the two regions. The path metric with cross edges (common site - common
  site, torus length) does this: every path is at least the projected distance, the direct edge attains it. Inside a copy nothing changes, so the row sums and standing
  constraints are unchanged, and cross-copy kernels are zero. A bond of copy 2 that lies over U_1 is then far from Z in U_1 (its path must pass a common site over U_2).
- `restrictedGradBound` (SA `LawsOnProductsOfBalls` 241-243): off the image C_1 + 2 m_* rho, at distance >= w/5 - O(1) from Z; on the image use the weighted row bound.
  B-sum: bonds within w/10 give e^{-cw}, the others have distance >= w/10 - 3. All three sums are poly(m,X) e^{-cw}.
Remark on wording: the "edges of length zero" between copies in L3260 never occur, since the two common regions are disjoint. Harmless.
Holds. Sure.

## (d) Frames, free sets, gauge average (L3233, L3253, L3262)

- Matched spins with p_i in U^{+w/2} and diameters <= l give agreement in the sense of SA `LocalityOfTheDensities` 11-31 in U^{+w/3}: a core meeting U^{+w/3} has p_i in U^{+w/3+l}.
- The free set is determined by the occupied cores and the ground nearby (SA `GasOfASetting` 40-41, 141-157).
- Frames read only the upper field within frameReach (SA `FrameReadsItsBox` 9-18; needs 4 m + 5 < n), so full agreement holds one frameReach further in.
- The lower field over U is the same function of the near coordinates in both systems (SA `SettingsOfAStep` 41-58).
- Gauge average: `act_local`, SA `EffectiveDensityOfAStep` 70-74, needs data and gauges within one site; on separated sets the gauges are independent. So the average is one and
  the same Markov kernel applied to both laws, and it contracts total variation.
Holds. Very sure.

## X.4, (141) (L3264-3278)

Widths b -> b/L + 2 + w stay <= C sqrt(m); separations exceed 10 w. Replacing the lowest step first means that every error is taken under the *true* law of the upper state;
each single channel keeps the true marginal, so exceptional null sets are never charged. Errors sum: sum_i C exp(-c (log nL^i)^2) <= C' exp(-c'(log n)^2).
Holds. Sure.

## (e) (419) (L7830-7847)

Claimed: E |Cov(F_Y, F_Z | upper state)| <= C exp(-c (log m)^2) for unbounded readings, and the sum over pairs and levels gives (417).
- Bounded tests give the joint law of (readings, bond scores) as gas/chart law: SA `CaseMeanIsAMeanOfTheGas` 9-25. Readings are gauge invariant, bond scores are invariant because the gauge is one at
  the bases. For a fixed cutoff the scores are bounded on all labels, so the identification of the conditional means (409) uses bounded tests only.
- Adding the bond scores leaves the covariance unchanged: mean zero given the lower state and bases (SA `TheScoreOfABond` 17-20), disjoint bond sets for Y and Z.
- Scales: X <= C m^{80} gives l = O(m^{8/9}), w = m^{19/20}, w/l >= c m^{11/180}. l = O(X^2). So (a)-(d) apply.
- Success: bond scores are *equal* (SA `ScoresOfTwoSettings` 8-17); readings differ by <= C (1+s_u) e^{-cw} by (410), whose radius condition (m' >= R/64) holds for m' = w/2.
- Failure: Hoelder 1/4 + 1/4 + 1/2. The failure probability is uniform in the upper state; the fourth moments are averaged over it with (418). In the independent copies the marginals are the same.
- (418) L7828: numerator SA `ScoredMassOfAField` 8-20 with the density law `DensityOfTheStateAlongTheFlow` 10-20, denominator the cap bound L2083.
- At most m^8 pairs, distance >= (d(y,z)-1) L^{t-j-1}; sum over m = n L^i converges and depends on n only.
- (409)-(410) (L7694-7811) rechecked: division by U_j only in the cold part, bounds (413)-(415) close, (416): 2L^4(C_0+e^{-bX}) + 32a <= s_1 = 2L^4(C_0+2) + 40a. Forgetting: SA `GasBlocksForget` 7-19 with two
  identity terms, `HatsOfAgreeingGroundsProof` 84-136, `ForgettingOfTheResponseReturnsProof` 104-130; unmarked sites: `GroundOfAMirror` 9-15, `SizeOfTheResponseReturnsProof` 254-313; marked sites: 214-227.
Holds. Sure.

## (f) XL.1 (L8003-8021) and (459) (L8568-8586)

XL.1:
- p <= 4 nu^4 = O((log n)^4) factors; one region is split off at a time against the union of the rest, so at most p errors. (138) allows any second set.
- Separation c r m/n >= c m^{24/25} > 10 m^{19/20}. l = X^{1/90} + (log m)^{12} = O(X^{12}), so the contraction constant is still small; error e^{-c (log m)^{12}} per split.
- Moments: 2p-norm of a score <= C(m^4 log(2+X) + p); product cost exp(O(p log m)) = exp(O((log m)^5)), beaten by e^{-c (log m)^{12}}.
- Subtraction (428): at incoming level j' the tail is sum_{i>j'} L^{4(t-i)} b_i with |b_i| bounded uniformly ((416) at the identity ground), hence <= C (m/n)^4 <= C m^4, and the number of
  descendants is also <= C m^4. Under the conditional mean the tail loses exactly its term i = j'+1, matching (409).
(459):
- Sixteen factors, regions c m apart; X = x_j comparable with h + t - j and with log m; l of order (log m)^2; (1+l)^4 e^{-bX} <= 1/2 for h above a fixed threshold.
- Error per level C m^C e^{-c (log m)^2}, m = n L^i, i >= 0: the sum depends on n, i.e. on h and rho, not on t, K or beta. Last product: Hoelder and (418) on the fixed grid with x_t comparable with h.
- Then (457) (exponent 256+64+16+4+1 = 341) and division by b^4 give (458) with one and the same subtraction for all periods.
Holds. Sure.

## Remarks (no gaps)

1. (410) is stated for x_t -> infinity (L7718) but (459) uses it at a fixed large x_t (L8583-8584). The proof gives constants that are uniform once the terminal coupling is above a fixed threshold (L7788, "once the terminal
   coupling is large"). Suggested wording for L7718: "there is x_* depending on the table and the stencil bounds such that for x_t >= x_*".
2. The comparison is used at more places than the three named. With changes: (158) L3534; an improved form at fixed h, L4451-4475; cubes instead of slices, L7500; (469) L8767, with (1+s)^3 in place of 1+s;
   polynomial bounds in further parameters, L12026 and L12210; products with extra factors, L15354-15356. As a quoted result: L9599, L9616, L11602. I looked at these places only for the hypotheses of the
   comparison (log m = O(X), X <= C m^{80}, separation, moments): as far as stated there they are met, and (1+s)^3 needs only higher fixed moments. I did not check the arguments around them, in particular
   not (463)-(468).
3. (483) uses the comparison only through (458)-(459) -> (460) -> (461) L8606, which enters at L9066 and L9107. The other input of (483) from XLVI-XLIX, (463)-(468) and (470)-(482), rests on estimates for one state and on
   the response statements, not on the two-copy comparison (L8991 says so for XLIX); (469) does use it but is not used for (483). A fault in (463)-(468) would also bring down (483); I did not check them.

## What was read, and what was not

Read in T56: L2004-2100, L2302-2330, L3177-3280, L3526-3540, L4440-4475, L7440-7510 (parts), L7694-7850, L7986-8022, L8522-8600, L8640-9031, L9031-9238, L9585-9620, L11596-11606, L12000-12036, L12196-12214, L15330-15362 (only for the use of the comparison, not checked).
Read in SA: the files cited in these passages, at the cited lines. Seventeen cited files were missing and were fetched on 2026-12-24 with the command of the task sheet (all "ID OK", new files only): FarObservablesSplitOverAStep,
GroundOfAMirror, ColdHalfOfTheResponse, HatsOfAgreeingGroundsProof, ForgettingOfTheResponseReturnsProof, SizeOfTheResponseReturnsProof, SizeOfAGasBlockProof, ResponseLessTheShareReturnsProof, SharesAreACurvatureFamily,
FormOfTheShares, WilsonSharesAreACurvatureFamily, FormsOfAFamily, FamiliesAtConstantCurvature (all for XXXVI and X.2), ActionOfAColdFieldProof, FromConcentrationInOneBoxProof, FromTheParametersAreDrawnParametersProof,
TheParametersAreDrawnParametersProof (for VI.1-VI.2). They say what T56 quotes them for.
Not read: SA proofs in general (only the statements and the proof lines cited); the definition files GasIsAWeight, LawOfAWeightOnSpins, ColumnsOfAWeightWithCores, OffsetsOfABlock, MarksOfAStep (absent, and not cited by these passages, so
not fetched; what `gibbsLaw`, `singleSiteKernel` and `IsAdmissible` mean was inferred from their use); (84), X.7, XXXIII, XXXIX and everything else in T56; `review.md` and the rest of `work/`.
Kept in this folder: `.edit.py`, `.edit2.py`, `.edit3.py`, small scripts that only edited this report.
