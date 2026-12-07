# Row 2338 check: identity-field subtraction of the periodic SU(2) Wilson pressure

Status: complete.

## Failure criteria set before reading the proposal receipts

- F1 lost factor 16: the fold must be 16 log(.) on the n^4 torus minus log(.) on the (2n)^4 torus, with the same 16 on A and on log I.
- F2 rate only in nS: any step where n is replaced by nS before the subtraction gives exp(-a nS) per site, which times n^4 is extensive, not decaying.
- F3 incompatible steps or tables: the two tori must use the same R_u, same x_j, same constants; independent tables kill the cancellation.
- F4 first below-floor level: any use of a coupling index with x_j < y.

## Sources read (release 3932084a9b82, cloned into the lane scratch folder `sa-release`)

All paths below begin at `YM4 Lean/YangMills/`.

- Construction/FreeEnergiesOfTheFlow/FreeEnergyDefs.lean 11-12 (torusPartition = wilsonPartition at fineSide), 13-14 (flowFunctionalAtTrivial), 18-19 (CouplingsAboveFloor, inclusive j <= t), 20-23 (HoldsForAdmissibleParameters), 24-29 (IsFlowStep), 30-33 (blockActivityAtTrivial).
- MassOfTheFlow.lean 7-12 (flowFunctionalIntegral, a Prop definition); MassOfTheFlowProof.lean 16-20.
- ValuesOnTwoTori.lean 6-15 (blockActivityTwoTori, Prop definition; exponent carries n, not nS, line 15).
- ValueOfTheFlowAtTheFlatField.lean 6-15 (logFlowAtTrivialEqSum, Prop definition).
- ValuesAtFlatOnTwoTori.lean 6-17 (scaleRate with nS; logFlowAtTrivialTwoTori).
- ValuesAtFlatOnTwoToriProof.lean 51-117: one R from flowStepsExist (line 71) feeds both tori (72-73, 89); the n -> nS weakening is lines 101-107 (gcongr with hnnS : nS <= n, line 79).
- StepsOfTheFlowExist.lean 6-8.
- TheStatementsProvedTogether/FromSimilarityCarriesTheInfiniteLatticeProof.lean 107-108 flow_functional_integral; 118-119 exists_flow_steps; 120-123 freeEnergy_flatField_eq_sum; 125-127 block_activity_two_tori; 128-130 free_energy_trivial_field_two_tori; 131-133 free_energy_volume_growth.
- ClusterExpansionOfAStep/FieldsOnATorus.lean 32-33 (probability Haar on unit quaternions), 40 (trivialField), 43-44 (holonomy), 78-79 (fieldHaar product over sites x directions), 83-90 (plaquetteEnergy 1 - Re q, sum over x, mu<nu).
- ClusterExpansionOfAStep/WilsonWeightHasAnExpansion.lean 7-10 (wilsonWeight = exp(-beta * action)).
- ClusterExpansionOfAStep/TheFlowIsTheLawOfTheChain.lean 9-10 (flowCoupling, flowFunctional), 13 (wilsonPartition).
- ClusterExpansionOfAStep/FlowOfTheExpansion.lean 9-12 (couplingFlow 0 = (beta, wilsonWeight beta)).
- ResponseInTheExpansion/WeightsOfAnExpansion.lean 7-13 (fineSide, fineSide_eq = n*L^t).
- ResponseInTheExpansion/TowerAtTheParameters.lean 8-14 (HoldsOnParameterFamilies), 15 (flowCouplings = (couplingFlow).1).
- ResponseInTheExpansion/RunningCouplingSlope.lean 8-12 (FlowStaysAbove is strict k < j; HasLinearDescent).
- ContinuumLimit/RunAboveTheFloor.lean 16-17 (Run, inclusive), 22-36 (RunTable, descent field 30), 43-44 (runDomain), 108-111 (abs_flow_step_le needs only Run to t), 148-153 (total_flow_of_above_total), 176-199 (run_of_mem_domain).
- ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean 71-88 (stepParameters: side = T.side, n0 = T.n0, y1 = y; floorMin), 99-100 (L odd, L >= 2^40), 105 (rt > 0), 121 (B >= 1), 126 (fits).
- ../Formulation/FixedObservableContinuum.lean 71-101 (private continuum proof, arbitrary admissible Q, H and hroots).

## Verdicts in one table

| Claim | Verdict | Basis |
|---|---|---|
| 1 Exact identity | HOLDS, and more widely than stated | PROVED on paper from flow_functional_integral and fineSide_eq |
| 2 Subtraction bound | HOLDS as stated | PROVED on paper from three release statements; same proof as ValuesAtFlatOnTwoToriProof.lean 51-117, stopped before lines 101-107 |
| 3 Common table, t = k | HOLDS, but needs a fresh simultaneous choice with Q_A in the private predicate | PROVED on paper by rerunning 2306 C2-C6 with Q = Q_vol and Q_A and NoEscapingAtTables |
| 4 Stopping-level refinement | HOLDS for each fixed g0, along a g0-dependent infinite set | PROVED on paper from RunTable.descent and abs_flow_step_le |
| Usefulness of the residual target | The 9/1000 target on I is all of the hard problem. It is expected FALSE at every cold side in the perturbative range | ARGUED (small-volume physics), not proved |

## Claim 1 - HOLDS (PROVED on paper)

Sources. torusPartition p b t n = wilsonPartition b (fineSide p.side t n) (FreeEnergyDefs.lean 11-12). wilsonPartition b m = integral of wilsonWeight b m over fieldHaar m (TheFlowIsTheLawOfTheChain.lean 13). wilsonWeight b m W = exp(-b * sum over (x, mu<nu) of (1 - Re q_p)) (WilsonWeightHasAnExpansion.lean 7-10; FieldsOnATorus.lean 83-90). q_p = W(x,mu) W(x+mu,nu) W(x+nu,mu)^-1 W(x,nu)^-1 (FieldsOnATorus.lean 43-44). fieldHaar is the product of probability Haar on unit quaternions over sites and four directions (FieldsOnATorus.lean 32-33, 78-79). Re q = Re tr U / 2 under the quaternion-to-SU(2) isomorphism (2306 L2, CITED). For side m >= 3 the labels (x, mu<nu) are in bijection with geometric plaquettes. Fine sides here are at least L n0 >= 2^40 * n0. So Z_b(D^4) of the brief is torusPartition. fineSide L t n = n L^t (WeightsOfAnExpansion.lean 10-13). Hence fineSide L t (2n) = 2 n L^t: the two fine sides are D = n L^t and 2D.

flowFunctionalIntegral (MassOfTheFlow.lean 7-12, exported as flow_functional_integral at FromSimilarity...Proof.lean 107-108) gives, for every admissible step p, every real b, every t and every n != 0: F measurable, F(V) > 0 for all V, F bounded above, integral of F over fieldHaar n equals torusPartition p b t n, and that partition is > 0.

Derivation. F(t,n;1) > 0, so I(t,n) = (integral of F)/F(t,n;1) = Z(nL^t)/F(t,n;1) > 0 (pulling a constant out of the Bochner integral needs no integrability). So log Z(nL^t) = log F(t,n;1) + log I(t,n). Apply at n and 2n with the same b, t and p:
Phi(nL^t) = 16 log Z(nL^t) - log Z(2nL^t) = A(t,n) + 16 log I(t,n) - log I(t,2n).

Strongest quantifiers. Every admissible p = T.stepParameters y (admissible when y >= T.floorMin, by T.Admissible.fits, ParametersOfARenormalizationStep.lean 126), every real b, every t, every n >= 1. No floor, block-side or nS condition is needed.

Controls. (i) couplingFlow p b 0 = (b, wilsonWeight b) (FlowOfTheExpansion.lean 9-10). At the identity field every q_p = 1, so F(0,n;1) = 1 and A(0,n) = 0, for every b. This agrees with the empty sum in logFlowAtTrivialEqSum at t = 0. (ii) At b = 0, t = 0: F = 1 everywhere, Z = 1 (probability measure), I = 1, A = 0, Phi = 0. The identity reads 0 = 0. (iii) A per-site multiplier c^(number of sites) changes 16 log F(n) - log F(2n) by 16 n^4 log c - (2n)^4 log c = 0 (coarse sites; fine sites give the same with L^(4t)). It leaves I unchanged. (iv) A common per-connected-torus multiplier c > 0 shifts A by 15 log c and leaves I unchanged. The identity then fails by 15 log c. So Claim 1 depends on the exact normalization "integral of F = Z" at MassOfTheFlow.lean line 11. The release fixes that normalization. Failure criterion F1 (factor 16) is not met: 16 is the volume ratio (2n)^4/n^4, Lean-checked below.

## Claim 2 - HOLDS (PROVED on paper; ingredients carry compiled receipts)

Ingredients, each a Prop definition with a separate exporting theorem:
- logFlowAtTrivialEqSum (def: ValueOfTheFlowAtTheFlatField.lean 6-15; theorem freeEnergy_flatField_eq_sum: FromSimilarity...Proof.lean 120-123). Under the floor, for every step list R with IsFlowStep for s < t and every block side n: log F(t,n;1) = sum over u < t of L^(4(t-1-u)) n^4 b_u(n), with b_u(n) = blockActivityAtTrivial lam (R u) (fineSide L (t-1-u) n) 0.
- blockActivityTwoTori (def: ValuesOnTwoTori.lean 6-15; theorem block_activity_two_tori: lines 125-127). There is nS >= 1 depending only on (T,y). For the same R, block sides n <= n', and nS x_t^(1/100) <= n: |b_u(n) - b_u(n')| <= 2 exp(-T.rt L^(t-1-u) n / 2^10). The exponent carries n, not nS (line 15).
- flowStepsExist (def: StepsOfTheFlowExist.lean 6-8; theorem exists_flow_steps: lines 118-119). Under the floor, one R : N -> StepSetup exists with IsFlowStep for all s < t. R does not depend on the torus side, because StepSetup carries a TorusFunctional, a function of every side. So one R serves both volumes (criterion F3 not met).

Derivation. Combine the three HoldsForAdmissibleParameters statements exactly as ValuesAtFlatOnTwoToriProof.lean 53-66 does: rt0 = pointwise minimum of the three positive functions, y0 = max(y1, y2, y3, T.floorMin). For n, 2n block sides (L | n gives L | 2n, and 2n >= n >= L n0) and nS x_t^(1/100) <= n, set j = t-1-u. Since (2n)^4 = 16 n^4:
A(t,n) = 16 n^4 sum_{u<t} L^(4j) (b_u(n) - b_u(2n)),
|A(t,n)| <= 32 n^4 sum_{0<=j<t} L^(4j) exp(-a_* L^j n), with a_* = T.rt/2^10 > 0 (rt_pos, line 105).
(u -> t-1-u is a bijection of {0..t-1}; the release uses Finset.sum_range_reflect for this, ValuesAtFlatOnTwoToriProof.lean 111-113.) This is the per-term inequality at ValuesAtFlatOnTwoToriProof.lean 89-102 with n' = 2n, taken before the gcongr step at 104-107 that replaces n by nS. Criterion F2 is avoided because n is kept until after the subtraction.

Second inequality. For n, m >= 1, n m >= n + m - 1 (Lean-checked as side_shift). With m = L^j: exp(-a_* L^j n) <= exp(-a_* n) exp(-a_*(L^j - 1)). So |A| <= C_* n^4 exp(-a_* n) with C_* = 32 sum_{j>=0} L^(4j) exp(-a_*(L^j - 1)).

Finiteness of C_*. The ratio of successive terms is L^4 exp(-a_* L^j (L-1)), which tends to 0, and L >= 2^40 (line 100). Explicit bound: exp(-u) <= 720/u^6, so term_j <= 720 e^(a_*) a_*^(-6) L^(-2j), and the sum is at most 720 (4/3) e^(a_*) a_*^(-6). So C_* <= 30720 e^(a_*)/a_*^6. With n^4 e^(-a_* n) <= 120/(a_*^5 n): |A(t,n)| <= 3686400 e^(a_*)/(a_*^11 n), uniformly in t and b. Ratio check at fixed large n: successive j-terms have ratio at most L^4 exp(-a_* n (L-1)) < 1 once n > 4 log L/(a_*(L-1)), so the sum is at most about its first term exp(-a_* n). This agrees.

Contrast. ValuesAtFlatOnTwoTori.lean 6-17 alone gives |log F(2n) - 16 log F(n)| <= 16 n^4 sum_j scaleRate(nS, j), with nS in the exponent. That bound is extensive and does not decay.

Strongest quantifiers. There is a positive function rt0 on chain parameters. For every T with T.Admissible, T.ColdStepHolds and T.rt <= rt0(T), there is y0. For every y >= y0 with ExpansionHolds (T.stepParameters y), there is nS >= 1 such that, for all real b and all t with x_j(b) >= y for every j <= t, and every nonzero n with n and 2n block sides and n >= nS x_t^(1/100): both F values are positive and |A(t,n)| <= 32 n^4 sum_{j<t} L^(4j) exp(-a_* L^j n) <= C_* n^4 exp(-a_* n). Call this predicate Q_A(T,y).

## Claim 3 - HOLDS with a fresh simultaneous choice (PROVED on paper)

Q_A has the outer shape HoldsForAdmissibleParameters. So 2306 C2 applies to it verbatim. Lift it to HoldsOnParameterFamilies (TowerAtTheParameters.lean 8-14) with (L0, rt0, C0) = (0, the rt0 of Q_A, 0). Then use response_parameters_admissible and .and. The private theorem fixed_observable_continuum_of_no_escape takes an arbitrary admissible Q (FixedObservableContinuum.lean 71-74). So take Q = Q_vol and Q_A and NoEscapingAtTables.

A fresh choice is required. The 2306 table was selected for Q_vol and NoEscapingAtTables only. Nothing in that selection forces T.rt <= rt0_A(T) or y >= y0_A(T). So that table is not shown to satisfy Q_A. The repair costs nothing: put Q_A into Q before L5 is applied.

Order of choices, in the private proof's own order (lines 84-101):
1. Choose L0, then any odd L >= L0.
2. One table (T, y, Kr, lam, c_r) with side L, RunTable and Q(T,y). This fixes nS_A, a_* and C_*.
3. X and H = max(X, Bs + gamma^(-2) + 1).
4. M and delta from root H. hroots holds eventually in k, uniformly in g0 in (0, delta): least root, b_k in runDomain, IsTunedAt and H <= P_k.
5. Fix g0. The no-escape conjunct then gives a finite W'(g0) with y <= P_k <= W' for all k >= K0 (2306 C4, unchanged).

For k >= K0: run_of_mem_domain (RunAboveTheFloor.lean 176-199) gives Run T y b_k k, the inclusive floor through k. total_flow_of_above_total (148-153) gives x_k = P_k <= W'. flowCoupling and flowCouplings are both (couplingFlow).1 (TheFlowIsTheLawOfTheChain.lean 9; TowerAtTheParameters.lean 15).

Conclusion at t = k. For every n with L | n and n >= n_A(g0) = max(L n0, nS_A W'^(1/100)), and every k >= K0:
|A(k,n)| <= C_* n^4 exp(-a_* n) <= 3686400 e^(a_*)/(a_*^11 n).
C_* and a_* depend only on T. nS_A depends only on (T,y). W' and n_A depend on g0 but not on k. Both volumes use the same table, the same b_k, the same t = k and the same R. The cutoff set {k >= K0} is common to all g0 in (0, delta).

Dyadic entrance. r = 2^s r0 with L | r0 makes n = r and 2n block sides, because L is odd (Lean-checked as odd_dvd_two_pow_mul). After the table and the anchor are fixed, enlarging s meets n >= n_A(g0) and n >= n_1 = 3686400000 e^(a_*)/a_*^11. This gives |A| <= 1/1000.

## Claim 4 - HOLDS per fixed g0 (PROVED on paper)

Sources. RunTable.descent : HasLinearDescent p lam c_r (RunAboveTheFloor.lean 30). For b >= y, any j with FlowStaysAbove p b j (strict: every k < j has x_k >= y, RunningCouplingSlope.lean 8-9) and any i <= j: lam(j-i) - c_r <= x_i - x_j (10-12). abs_flow_step_le (RunAboveTheFloor.lean 108-111): Run T y b t implies |x_{t+1} - x_t| <= 2 T.B. Its hypothesis is the run through t only, so x_{t+1} may lie below the floor. B >= 1 (line 121).

Derivation. Fix g0 and k >= K0, and set b = b_k (b_k > y + 2B >= y). Take an integer J >= 1 with lam J > W' - y + c_r. Suppose Run(k+J). Descent with i = k, j = k+J gives x_{k+J} <= W' - lam J + c_r < y, a contradiction. Run(k) holds, so there is a least m in (k, k+J] with x_m < y. Put t = m - 1 = k + h with 0 <= h <= J-1. Run(t) holds, and the step bound gives y <= x_t < x_{t+1} + 2B < y + 2B.

Which flow. Everything beyond k uses only couplingFlow(p, b_k, .).1, the release's flowCoupling: Run, descent, the step bound and Claim 2's floor. The total-density coupling u_j enters only at j <= k (tuning, P_k, W'), where total_flow_of_above_total gives agreement. No agreement beyond k is needed.

Criterion F4 (use of the first below-floor level) is not met. x_{t+1} only locates t, and it enters only through the step bound, whose hypothesis is Run(t). No cold estimate is evaluated at x_{t+1}.

Application. Claim 2 at (b_k, t = k+h) needs only n >= nS_A (y+2B)^(1/100) (with n >= L n0 and L | n). This threshold does not depend on g0 or W'. Since h(k) takes values in {0, ..., J-1}, some h* recurs on an infinite set K*(g0) of cutoffs. Fine side n L^(k+h*), mesh L^(-k), physical side n L^(h*). Both cubes use the same b_k and the same t.

Alignment. Coarse side n = r/L^(h*) must be a multiple of L. That means L^(h*+1) | r, and since L is odd (L^(h*+1) odd), L^(h*+1) | 2^s r0 if and only if L^(h*+1) | r0 (Lean-checked). Two ways to arrange it: (a) choose n after h*; or (b) after g0 is fixed, choose r0 a multiple of 8 L^J, which aligns every h < J. J depends on W'(g0), so r0 then depends on g0. The same is true in 2306. With r0 fixed before g0, no uniform alignment is proved, because W' is not known to be bounded uniformly in g0. Claim 2's lower bound on n is kept: n = 2^s r0 / L^(h*) >= 2^s r0 / L^(J-1), so enlarge s. The t = k conclusion of Claim 3 stands independently.

## The 1/1000 split

Fix n as in Claim 3 with |A(k,n)| <= 1/1000 (n >= max(n_A(g0), n_1), L | n). For every k >= K0:
Phi(nL^k) <= 1/1000 + [16 log I(k,n) - log I(k,2n)].
So 16 log I(k,n) - log I(k,2n) <= 9/1000 on any infinite set of k >= K0 implies Phi <= 1/100 there. The set {k >= K0} is an infinite cutoff set common to all g0. Under Claim 4 the same holds at t = k+h* on K*(g0), with physical side n L^(h*). This is a sufficient one-sided target only. Nothing here proves it.

## What follows for the open physics (ARGUED or CITED unless marked)

1. Field-dependent density. Apart from at most 1/1000, all of Phi now sits in the normalized integral I. The release bounds log I only extensively. freeEnergyUpperBound (FreeEnergyFromAbove.lean 6-12) gives log I <= (log 2 + 2E) n^4. freeEnergyLowerBound (FreeEnergyFromBelow.lean 6-11) gives log I >= -(C1 + 6 log x_t) n^4. Their fold is O((1 + log x_t) n^4), not small. No release statement bounds the fold of log I by a constant, let alone by 9/1000.
2. Ordinary-time neutral and flux weights. F(t,n;1) is one number per torus and carries no sector information. By the exact Wilson transfer bound in 2306 C7 (CITED; it covers all electric-flux sectors), 16 log I(n) - log I(2n) >= 8 log sum_a (lambda_a/lambda_0)^D - |A|. The 9/1000 target therefore forces sum over a >= 1 of (lambda_a/lambda_0)^D <= e^(1/800) - 1, about 1.25e-3, for neutral and flux states alike, together with a non-degenerate top eigenvalue. Flat connections other than the identity (commuting holonomies, torelons) contribute to I, not to A.
3. SU(2) gap. If proved, the target gives Phi <= 1/100 and hence E_a D >= log 800, about 6.7, for every excited state: a finite-volume gap of at least about 6.7/r in physical units at side r, uniform over the cutoff set. The infinite-volume gap stays open.
4. Physical expectation (ARGUED, not proved). At t = k (or k+h*) the coarse coupling is x_t >= y >= 2^1600, so g^2 = 4/x_t is about 2^-1598. For any n below the confinement length of that coupling (of order exp(c x_t) coarse units), the box is perturbative. Its low states have E D of order g^(2/3) or less (Luescher small-volume spectrum), so Phi >= 8 log(many) is far above 1/100. The fixed-box one-loop count gives Phi of about (45/2) log x_t (2306 T3, CITED), here about 2.5e4. So the 9/1000 target is expected false at every cold side in the perturbative range. It can hold only at n beyond the confinement scale of a coupling >= 2^1600. That requires the large-volume clustering or gap at weak coupling, which is the original problem. The subtraction removes only a quantity that is already at most C_* n^4 exp(-a_* n). It is valid but does not move the difficulty.

## Receipts and provenance

- Release kernel receipts (compiled axiom index, CITED from row 2306, read by OpenAI Codex from the row-1455 build; not re-run here). axiom-index.out line 10: free_energy_trivial_field_two_tori -> [propext, Classical.choice, Quot.sound]. Line 11: flow_functional_integral -> same three. block_activity_two_tori, freeEnergy_flatField_eq_sum and exists_flow_steps are not listed by name. They are constants in the proof term of free_energy_trivial_field_two_tori (FromSimilarity...Proof.lean 128-130), and Lean's axiom collection is transitive. So their axiom sets are subsets of the same three. That is a deduction, not a direct lookup. I found no compiled release build on the laptop or the Mini, so I could not run a direct lookup, and I did not build the release.
- Statements with release proofs: flowFunctionalIntegral, logFlowAtTrivialEqSum, blockActivityTwoTori, flowStepsExist, logFlowAtTrivialTwoTori, HasLinearDescent (as a RunTable field), abs_flow_step_le, run_of_mem_domain, total_flow_of_above_total. Only the first and the two-torus theorem have a direct index entry here. The others are covered through 2306's L4/L6 entries or the transitive argument.
- Verified on paper only (this note): Claims 1-4 as assembled, the explicit C_* and n_1 bounds, the 1/1000 split, and the fresh-choice requirement. No Lean statement of Claims 1-4 exists. The release cannot be imported on the Mini (2306 records an interpreter memory abort).
- Lean 4.36.0 kernel, this run (core Lean only, plain decide or proof terms, no sorry, no native_decide). File cmter-check-flat-flow/FlatFoldArith.lean, folder /Volumes/SANDISK SSD/lean-replay/r2338 on the Mini. Proved: (2n)^4 = 16 n^4; 16*2 = 32; (a+1)+(b+1) <= (a+1)(b+1)+1; 1+9 = 10 and 10*100 = 1000; 5! = 120 and 6! = 720 as products; d odd implies (d | 2^s r iff d | r); 720*4 = 960*3, 32*960 = 30720, 30720*120 = 3686400. Exit 0. Verbatim output:

```text
'FlatFold.volume_ratio' depends on axioms: [propext]
'FlatFold.fold_coefficient' does not depend on any axioms
'FlatFold.side_shift' depends on axioms: [propext, Quot.sound]
'FlatFold.budget_split' does not depend on any axioms
'FlatFold.factorials' does not depend on any axioms
'FlatFold.odd_dvd_two_pow_mul' depends on axioms: [propext, Quot.sound]
'FlatFold.explicit_constants' does not depend on any axioms
```

  The first attempt failed on an unknown Mathlib-only constant (Nat.Prime.coprime_iff_not_dvd) and was fixed with a gcd proof. Free memory before the runs: 40%, 57%, then 39% for the final rerun. The final rerun started 1 point below the 40% rule. It was a seconds-long core-Lean file.
- No floating-point computation was used.

RESULT: Claims 1-4 HOLD as hand proofs from the pinned release. (1) Phi(nL^t) = A + 16 log I(t,n) - log I(t,2n) holds for every admissible step, real beta, t and n >= 1. (2) |A| <= 32 n^4 sum_{j<t} L^(4j) e^(-a_* L^j n) <= C_* n^4 e^(-a_* n) with one step list R for both tori, n kept until after subtraction, and C_* <= 30720 e^(a_*)/a_*^6. (3) This holds at t = k for all late k on a freshly chosen common table with Q_A in the private predicate; the 2306 table alone is not shown to carry Q_A, and the n threshold depends on g0 through W'. (4) It holds at t = k+h* (h* < J, recurring) with the g0-free threshold nS(y+2B)^(1/100), along a g0-dependent infinite set; alignment needs L^(h*+1) | r0. With |A| <= 1/1000, the one-sided target 16 log I(k,n) - log I(k,2n) <= 9/1000 on an infinite common set suffices for Phi <= 1/100. The first unproved step is that I-target itself. The release bounds it only extensively, and small-volume physics (ARGUED) predicts it fails at every cold side below the confinement length of a coupling >= 2^1600. The subtraction is valid but does not reduce the gap problem.
