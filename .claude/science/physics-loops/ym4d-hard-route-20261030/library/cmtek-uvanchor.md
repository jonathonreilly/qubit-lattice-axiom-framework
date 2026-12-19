# Row 2299 `cmtek-uvanchor`: the ultraviolet anchor (Sigma-1), a bounded pressure defect at one small physical side

Author: Claude Fable 5.2 (laptop subagent), 2026-12-06. Not checked by another model.
Labels: PROVED / CHECKED (by whom) / ARGUED / GUESSED / CITED (file, line).

Plan (written before any reading or computation):
0. Read the primary files for what is already proved (Balaban as rebuilt in the record; the SA release; the October release).
1. Fix GUIDE criteria, then run the guide.
2. Prove the anchor on one family, or state the first missing estimate, or apply the kill rule.
3. T1-T3, RESULT.

Status: complete. See RESULT at the end. Summary: the anchor is a corollary of three compiled theorems of the
Sussman-Alpoge Lean release (section 2.3, Theorem A in section 4); the spectral form follows by Lemma S.

## 1. GUIDE criteria (written before any computation of this run; after the reading of section 2)

Order of work, stated plainly: I read the cited theorems first (the brief's "FIRST" section). That reading
found a kernel-compiled theorem of the Sussman-Alpoge Lean release that has the form of the anchor
(section 2.3). I wrote these criteria after that reading and before running any script. No number of this
run existed when they were written.

What the guide can and cannot show. Every item below is floating point or a hand count. None is a proof
step. G1 tests one hand lemma of this note (Lemma S, section 4) on an exactly solvable model: a violation
would refute the lemma; agreement proves nothing. G2 and G3 test the shape "bounded at fixed physical side,
logarithmic in the effective coupling" on the same model; that model is two-dimensional, so it says nothing
about four-dimensional running.

Model for G1-G3: two-dimensional SU(2) Wilson theory on the n x m periodic torus, same one-plaquette weight
exp(-beta(1 - Re tr U/2)). Exact formula (character expansion, recalled; standard):
Z(n, m) = z_0^{nm} sum_{d >= 1} lambda_d^{nm}, lambda_d = I_d(beta)/I_1(beta), d the dimension of the
representation. The transfer operator on a ring of n links has the simple eigenvalues z_0^n lambda_d^n.
Two-dimensional defect: Phi(n; beta) = 4 log Z(n, n) - log Z(2n, 2n). The extensive factor cancels.

- G1 (falsifier for Lemma S, two-dimensional form). Lemma S in dimension two reads
  sum_d lambda_d^{n^2} <= exp(Phi(n; beta)/2). Test on the grid n in {2, 4, 8, 16, 32},
  beta in {0.5, 2, 8, 32, 128, 512, 2048, 8192}. FAIL if any grid point violates the inequality by more
  than 1e-9 relative. PASS otherwise. Bounding direction: a FAIL refutes Lemma S; a PASS does not prove it.
- G2 (shape at fixed physical side). With kappa = beta/n^2 held fixed (the two-dimensional calibrated
  family: g^2 has dimension of inverse area), Phi(n; kappa n^2) must converge as n grows. PASS if
  |Phi(32) - Phi(16)| < 0.01 at each kappa in {0.25, 1, 4, 16, 64}. A FAIL would say that even the solvable
  twin has no anchor, and I would then distrust the reading of section 2.3.
- G3 (T3 shape). At fixed n and beta -> infinity, the mode count gives Phi ~ (3/2) log beta (one flat
  direction of the torus per ring, 4 x 1/2 - 1/2). PASS if the fitted slope of Phi against log beta between
  beta = 2048 and 8192 at n = 4 lies in [1.4, 1.6].
- G4 (hand ledger, four dimensions; no computation). Count of quadratic directions at fixed lattice volume
  V = n^4 for SU(2): 12V link directions, 3V - 3 gauge directions at the trivial connection, 12 constant
  modes of which 3 are global gauge and 9 are quartic. Prediction for log Z: -((9V - 9)/2 + 9/4) log beta
  + log log beta, so Phi_2 ~ (45/2) log beta + 15 log log beta. Criterion: this must reproduce the record's
  one-loop count (row 2214 section 5; row 2283 section 7). The log log beta term rests on the logarithmic
  divergence of the four-matrix SU(2) Yang-Mills integral (recalled: Krauth and Staudacher; not re-read).
  For compact U(1): 4V link directions, V - 1 gauge directions, 4 flat directions, so log Z ~
  -((3V - 3)/2) log beta and Phi_2 ~ (45/2) log beta with no running. Any bound I prove must be at least
  this large when the effective coupling at the box goes to zero (T3), and must be unbounded for U(1) (T1).

## 2. What the cited theorems give

Sources opened in this run. Balaban: the OCR text layers `~/ym4d-lead/papers/cmp109.txt`, `cmp119.txt`,
`cmp122b.txt` (formulas are garbled in places; I quote words, not formulas). The Sussman-Alpoge Lean release
(Ethan Sussman and Levent Alpoge, with OpenAI Codex; commit 3932084a9b82, the read-only checkout on the Mac
mini that the lead's row 1455 replay built). The Sussman-Alpoge informal account `raw_I.tex` L4205-4235.
Record notes: `library/lit-balaban.md`, `library/prior/sa-ym4-lean-trajectory-opus.md`,
`library/cmte-pressure-opus.md` section 5, `library/cmtej-cruxledger-anthropic.md`,
`library/cmtej-cruxledger-openai.md` section 3, FINISH.md L5-48. Paths "R/" below are relative to the
release folder `YM4 Lean/`.

### 2.1 Balaban's published series: all but three parts, and none of the three is in print

- CITED, CMP 122 (1989) 355, Theorem 1 (`cmp122b.txt` L23-25): "If the sequence of the effective coupling
  constants is contained in an interval ]0, gamma] with a sufficiently small positive gamma, then the
  effective densities rho_k have the form, and satisfy all the conditions and bounds, described in Sect. 2
  [III]." Its consequence (0.1) (L33-37, OCR): chi exp(-A(U_k) - E_- |T_eta|) <= rho_k <= exp(E_+ |T_eta|),
  "with the constants E_-, E_+ independent of k, T_eta, U_k".
- Boundary condition: periodic torus of fixed side 2 L^m in continuum units, mesh eps = L^-K
  (`cmp109.txt` L164-182). So the theorem is at a fixed physical side, uniformly in the mesh. That is the
  setting of the anchor.
- Normalisation: rho_0 = exp[-(1/g_0^2) A - E], "E is a normalization constant" (`cmp119.txt` L33-36); it
  "is defined in fact as a sum of all such expressions [one-step vacuum energies] for all the lattices T^(k)
  as the small field regions" (`cmp119.txt` L968-971). So (0.1) bounds log Z(T) - E(T) on one torus T.
- Zero modes: the lower bound keeps the factor chi exp(-A/g_K^2). Its Haar integral over the unit-scale
  torus is positive and depends on g_K. This is where the flat directions enter: the bound degrades like
  a power of g_K, that is like log beta_eff in log Z. Balaban states no separate zero-mode estimate.
- Status in the source. (a) The coupling hypothesis is assumed: CMP 109 Theorem 2 with (0.31) would supply
  it, and its proof "has not been published yet" (`cmp122b.txt` L27-32; `cmp109.txt` L582-592). (b) Several
  steps of the large-field papers are printed without proof (`library/lit-balaban.md` section 3, last row;
  that table is the raw account's reading, unchecked here). (c) No statement compares E(T) on two tori.
  The anchor needs 16 E(T) - E(2T) bounded uniformly in the mesh, and the torus of side 4 L^m is not of
  Balaban's form 2 L^m.
- Verdict: Balaban's series gives the anchor up to (a), (b), (c). It is a sketch of the anchor, not a proof.
  The Sussman-Alpoge account quotes the same theorem with the same single hypothesis (`raw_I.tex`
  L4209-4233) and supplies the hypothesis by its own clause (0).

### 2.2 The record's own route

- CITED, FINISH.md L44: "Full-law mass outside the chart: rarity | (AE-R), (HW), Z, DM,
  `library/one-window.md` | open. Most likely place for this route to fail".
- ARGUED: on the record's own rebuild the upper half of the anchor (log Z at most the flat-field value plus
  a volume term) integrates the full measure, large fields included. So on that route the anchor would wait
  on rarity. I did not trace this through the record's notes. The kill rule is not used, because section 2.3
  closes the anchor by another path.

### 2.3 The Sussman-Alpoge Lean release: the anchor is a stated and compiled theorem, up to the trajectory

CITED, each line read in the release source:

- (L1) `R/YangMills/Construction/FreeEnergiesOfTheFlow/GrowthOfTheFreeEnergy.lean` L6-16,
  `def freeEnergyVolumeScaling : Prop := HoldsForAdmissibleParameters fun T y => exists C nS, 0 <= C and
  1 <= nS and forall beta t, CouplingsAboveFloor (T.stepParameters y) beta t -> forall n n' [NeZero],
  IsBlockTorusSide n -> IsBlockTorusSide n' -> n <= n' -> nS * flowCoupling beta t ^ (1/100) <= n ->
  0 < torusPartition beta t n and 0 < torusPartition beta t n' and
  |log (torusPartition beta t n') - n'^4 / n^4 * log (torusPartition beta t n)|
  <= C * (1 + log (flowCoupling beta t)) * n'^4`.
  Proved: `theorem free_energy_volume_growth : FreeEnergies.freeEnergyVolumeScaling`,
  `R/YangMills/Construction/TheStatementsProvedTogether/FromSimilarityCarriesTheInfiniteLatticeProof.lean`
  L131-133, from `free_energy_upper_bound`, `free_energy_lower_bound`, `free_energy_trivial_field_two_tori`
  and `flow_functional_integral` (same file, L104-130).
- (L2) Definitions. `torusPartition l beta t n = wilsonPartition beta (fineSide l.side t n)`
  (`FreeEnergyDefs.lean` L11-12). `fineSide L t n = n * L^t` (`WeightsOfAnExpansion.lean`, `fineSide_eq`).
  `wilsonPartition beta m = integral of wilsonWeight beta m against fieldHaar m`
  (`TheFlowIsTheLawOfTheChain.lean` L13). `wilsonWeight beta = exp(-beta * wilsonAction univ W)`
  (`WilsonWeightHasAnExpansion.lean` L7-10). `wilsonAction` is the sum over x and mu < nu of
  `1 - Re(holonomy)` for unit quaternions, and `fieldHaar` is the product of Haar probability measures
  (`FieldsOnATorus.lean` L78-90). The real part of a unit quaternion is half the trace of the SU(2) matrix.
  So `wilsonPartition beta m` is the brief's Z_beta(m^4), same weight, same normalisation.
- (L3) `CouplingsAboveFloor l beta t := forall j <= t, l.y1 <= flowCoupling l beta j`
  (`FreeEnergyDefs.lean` L18-19). `IsBlockTorusSide p n := p.side divides n and p.side * p.n0 <= n`
  (`EffectiveDensityOfAStep.lean` L94). `(T.stepParameters y).y1 = y`, `.side = T.side`
  (`ParametersOfARenormalizationStep.lean` L71-87).
- (L4) The three inputs of (L1), as stated. Upper: `log Z <= log F(1) + (log 2 + 2E) n^4`
  (`FreeEnergyFromAbove.lean`), F(1) the blocked density at the trivial field. Lower:
  `log F(1) - (C + 6 log x_t) n^4 <= log Z` (`FreeEnergyFromBelow.lean`); the 6 log x_t per site is the
  Haar mass of the small-field ball, 12 link directions per site, and it is where the flat directions are
  paid. Two tori: `|log F_{n'}(1) - (n'/n)^4 log F_n(1)| <= n'^4 sum_j scaleRate(j)`, with
  `scaleRate T nS j = side^(4j) * 2 exp(-(rt * side^j * nS / 2^10))` (`ValuesAtFlatOnTwoTori.lean` L6-18).
  This is part (c) of section 2.1: the same extensive counterterm on both tori, with wrap-around terms that
  are exponentially small at each scale.
- (L5) The trajectory. `R/YangMills/ContinuumLimit/ReferenceRoots.lean` L9-23,
  `theorem bare_root_with_window_data {Q} (hQ : TotalDensities.HoldsAtAdmissibleParameters Q)`: there is
  L0 such that for every odd L >= L0 there are a table T, a floor y and constants with
  `(T.stepParameters y).side = L`, `RunTable T y Kr lam cr`, `Q T y`, and, for every H, some M and delta > 0
  with `8 <= torusSide L M` such that eventually in K, for all g0 in (0, delta), with
  g = `renormalizedBareCoupling L M K g0`, b = (g^2)^-1 and P = `TotalDensityFlow.coupling
  (T.stepParameters y) b K`: g is the least positive root of the reference equation,
  `b in runDomain T y K`, `IsTunedAt T y P K b`, and `H <= P`.
- (L6) `RunTable` (`R/YangMills/ContinuumLimit/RunAboveTheFloor.lean` L22-36) has the fields
  `adm : T.Admissible`, `floor : T.floorMin <= y` (floorMin >= 2^1600), `returns : ExpansionReturnsAt
  (T.stepParameters y)` and `bare : forall beta, y <= beta -> HasExpansion (T.stepParameters y) 0 beta
  (wilsonWeight beta)`. `IsTunedAt T y P K beta := (y <= beta and forall j < K, y <= TotalDensityFlow.coupling
  ... beta j) and TotalDensityFlow.coupling ... beta K = P` (`FirstPassageOfATunedPair.lean` L13-15).
  `total_flow_of_above_total` (`RunAboveTheFloor.lean` L148-152): under that first clause and a RunTable,
  `TotalDensityFlow.coupling ... beta j = flowCouplings ... beta j` for all j <= K. Its two hypotheses are
  the theorems `expansion_gives_total_flow` and `total_density_flow_unique`
  (`FromConcentrationInOneBoxProof.lean` L150, L153). `flowCouplings` and `flowCoupling` are both
  `(couplingFlow l beta j).1` (`TowerAtTheParameters.lean` L21; `TheFlowIsTheLawOfTheChain.lean` L9).
- (L7) No escape. `NoEscapingLevel T y L M` (`R/YangMills/ContinuumLimit/FixedReferenceLevelBound.lean`
  L13-18): for every r > 0, strictly increasing k and b with b_j > 0, `b_j in runDomain T y (k_j)`,
  `IsTunedAt` at its own level value, and `referenceResponse L M (k_j) (b_j) = r` for all j, the level
  values `TotalDensityFlow.coupling ... (b_j) (k_j)` do not tend to infinity. `NoEscapingAtTables Tb y`
  (L79-81): for every RunTable of (Tb, y) and every M, `NoEscapingLevel Tb y Tb.side M`. Proved at
  admissible parameters: `noEscapingTables_of_stageDecay` (L83-88) applied to
  `Formulation.stopped_covariance_vanishes`, as in `R/Formulation/FixedObservableContinuum.lean` L160.
- (L8) Bridge between the two "admissible parameters" predicates. `HoldsOnParameterFamilies`
  (`TowerAtTheParameters.lean` L14-20) and `theorem response_parameters_admissible :
  ResponseParametersToAdmissibleParameters` (`FromTheParametersAreDrawnParametersProof.lean` L58), with
  `ResponseParametersToAdmissibleParameters := forall P, HoldsOnParameterFamilies P ->
  TotalDensities.HoldsAtAdmissibleParameters P`. `TotalDensities.HoldsAtAdmissibleParameters.and`
  (`GlueAtDrawnParameters.lean` L17).

Hypotheses of (L1), in the brief's terms. Periodic hypercubic torus, untwisted. The running inverse coupling
must be at or above the floor y at every level up to the box level t ("CouplingsAboveFloor"). The box side n
in level-t units must be a multiple of L, at least L n0, and at least nS x_t^(1/100). Zero modes: paid by
the term 6 log x_t per site; no separate treatment. So the bound is finite exactly when x_t is bounded above.

Status in the source. A Lean 4.33.1 theorem. The lead's row 1455 build compiled the file: its `.olean` is in
the build folder (dated 2026-11-25, 95,872 bytes). My scan of `R/YangMills`, `R/Formulation` and
`R/Reconstruction` found no `sorry`, no `axiom` declaration, no `native_decide` and no `implemented_by`;
the one `sorry` of the release is `Challenge.lean` L262, the statement-only copy (row 1455 says the same).
I could not print the axioms of this theorem myself: see section 7. I read statements and the 100-line
proof of `freeEnergyVolumeScaling_of_bounds`. I did not read the proofs of its three inputs (about 9,000
lines in that folder).

What (L1) does not say: it holds at any bare beta whose flow stays above the floor. It names no family. The
anchor needs x_t bounded above along the family. That is (L5) with (L7), put together in section 4.

### 2.4 The October release

Not examined in this run. The brief asks for one family. Row 2260 (CITED from its FINISH row) found no
declaration linking the October per-period family to the Sussman-Alpoge family, so Theorem A below does not
transfer to (Oct).

## 3. GUIDE results (floating point, 40 digits; `cmtek-uvanchor/guide_2d.py` -> `guide_2d.out`)

- G1 PASS: 40 of 40 grid points satisfy sum_d lambda_d^{n^2} <= exp(Phi/2). Example: n = 2, beta = 8192:
  12.790 for Phi, 56.23 against 598.77. The inequality is far from sharp at weak coupling.
- G2 PASS: at kappa = 0.25, 1, 4, 16, 64 the values at n = 32 are 0.0098, 0.8638, 3.0689, 5.3316, 7.5093,
  and |Phi(32) - Phi(16)| <= 1.9e-3.
- G3 PASS: slope 1.5256 between beta = 2048 and 8192 at n = 4 (prediction 3/2).
- G4: the hand count gives (45/2) log beta + 15 log log beta for SU(2), which is the record's
  (q^4 - 1)[(3/2) log beta + log log beta] at q = 2, and (45/2) log beta for U(1). ARGUED, not computed.
- One change during the run: the first script called the Bessel function directly and failed to converge at
  beta = 16384. I replaced it by the backward recurrence for the ratios I_k/I_{k-1}. The values that the
  first script had already printed agree with the second run to all printed digits. No criterion changed.
- What the guide shows: Lemma S is not refuted on the solvable twin, and the twin has the anchor's shape.
  It gives no evidence about four-dimensional running. The proof below does not use it.

## 4. The proof

### Theorem A (the anchor on the Sussman-Alpoge family). PROVED by hand from the Lean statements (L1)-(L8)

There is L0 such that for every odd L >= L0 there are M in N+ and delta > 0 with 8 <= 2 L^M, such that for
every g0 in (0, delta) the following holds. Put beta_K = betaAt(L, M, K, g0) =
(renormalizedBareCoupling L M K g0)^-2. There are K0, a real n_* and S_0 < infinity such that for every
integer n with L | n and n >= n_*, and every K >= K0,

  0 <= Phi_2(n L^K; beta_K) = 16 log Z_{beta_K}((n L^K)^4) - log Z_{beta_K}((2 n L^K)^4) <= S_0 n^4.

So the anchor (Sigma-1) holds with r_0 = n (release units, a = L^-K), S = S_0 n^4, at every late cutoff.
M and delta are the ones the release's root lemma returns for the property Q below; see "Limits" for what
that means.

Proof.
1. Q_vol. Let P_vol(T, y) be the body of (L1). (L1) says: there is rt0 > 0 such that for every admissible T
   with `ColdStepHolds` and T.rt <= rt0, there is y0 with: for y >= y0, `ExpansionHolds (T.stepParameters y)`
   implies P_vol(T, y). `ExpansionHolds` is the pair (returns_at, wilson_expansion), and
   `(T.stepParameters y).y1 = y` (L3). So (L1) implies `HoldsOnParameterFamilies Q_vol` with
   Q_vol := P_vol: take the L0 of that definition to be 0 and its C0 to be 0, and drop the unused
   hypotheses. By (L8), `TotalDensities.HoldsAtAdmissibleParameters Q_vol`.
2. Q. Put Q := Q_vol and NoEscapingAtTables. By (L7) and `HoldsAtAdmissibleParameters.and` (L8),
   `HoldsAtAdmissibleParameters Q`.
3. The table. Apply (L5) to Q. Fix an odd L >= L0. This gives T, y, a RunTable, Q(T, y), and for each H the
   data M, delta. Take H := y. Fix g0 in (0, delta) and K0 from the "eventually". For K >= K0 write g_K,
   b_K = beta_K, P_K as in (L5).
4. Flow above the floor. By (L6), `flowCoupling (T.stepParameters y) b_K j = TotalDensityFlow.coupling ...
   b_K j` for j <= K. The first clause of `IsTunedAt` gives y <= x_j for j < K, and H <= P_K gives
   y <= x_K. So `CouplingsAboveFloor (T.stepParameters y) b_K K` holds, with x_K = P_K >= y >= 2^1600.
5. The unit-scale coupling is bounded above (the record's Lemma BND, re-derived here against the Lean text
   of (L7)). Claim: W' := sup over K >= K0 of P_K is finite. If not, choose K0 <= k_0 < k_1 < ... with
   P_{k_j} >= j; this is possible because every finite set of indices has bounded P. Put b_j = b_{k_j}.
   Then b_j > 0 (g > 0 by the least-root clause), b_j is in the run domain, is tuned at its own level value,
   and `referenceResponse L M (k_j) (b_j) = fixedPhysicalLevel g0 =: r` by the least-root clause, with r > 0
   (`fixedPhysicalLevel_pos`, `R/Formulation/FixedReferenceBump.lean` L315). The level values tend to
   infinity. Q(T, y) contains `NoEscapingAtTables T y`; with the RunTable and M it gives
   `NoEscapingLevel T y T.side M`, and T.side = L. That is a contradiction. So W' < infinity.
6. The ready-made inequality. Q(T, y) contains P_vol(T, y): constants C >= 0, nS >= 1. Let
   n_* := max(L n0, nS W'^(1/100)) with n0 = T.n0. Let L | n and n >= n_*. Then n and 2n are block torus
   sides (L3), n <= 2n, and nS x_K^(1/100) <= nS W'^(1/100) <= n because 1 <= x_K <= W'. P_vol at
   beta = b_K, t = K, n' = 2n gives
   |log Z_{b_K}((2n L^K)^4) - 16 log Z_{b_K}((n L^K)^4)| <= C (1 + log x_K)(2n)^4
   <= 16 C (1 + log W') n^4, by (L2) and fineSide L K (2n) = 2 (n L^K).
7. Put S_0 := 16 C (1 + log W'). The lower bound Phi_2 >= 0 is the brief's reflection positivity fact
   (also Lemma S, step 1, below). QED

Where each physical part sits. Extensive counterterm on both tori: (L4), two-tori statement. Large fields:
(L4), upper bound. Flat connections: (L4), lower bound, 6 log x per site. Running of the zero-mode coupling
to a bounded value at the side r_0: step 5, which rests on the release's stage decay (a cold coupling at
the unit scale forces a small reference covariance). No estimate of this note is new. The note's own work
is the assembly: steps 1, 2, 4, 5 and 6.

### Lemma S (from the anchor to the spectral form). PROVED by hand; inputs CITED

Setting: SU(2) Wilson weight on a periodic torus with sides (D_1, ..., D_4). CITED, standard (Luscher 1977;
Osterwalder and Seiler 1978; in the record: the positive Wilson character coefficients and the periodic
trace, `library/gap-phi-engine-astra62.md` L13, there CITED from the Sussman-Alpoge outline GL3 and GL8):
for each direction mu there is a positive self-adjoint transfer operator T_mu on the gauge-invariant
square-integrable functions of the slice, trace class, with Z = Tr T_mu^{D_mu}. The trace runs over the whole
gauge-invariant space, so over all electric flux sectors.

Statement. Let T be the transfer operator on the spatial cube D^3, with eigenvalues
lambda_0 >= lambda_1 >= ... >= 0 counted with multiplicity. If Phi_2(D; beta) <= S, then

  sum_{a >= 0} (lambda_a / lambda_0)^D <= e^{S/8},  so  #{a > 0 : (lambda_a/lambda_0)^D >= 1/e} <= e (e^{S/8} - 1).

Proof.
1. For a positive trace-class operator, Tr T^{2m} = sum lambda^{2m} <= (sum lambda^m)^2 = (Tr T^m)^2. So
   doubling one side at most squares Z. Doubling the three spatial sides of D^3 x 2D in turn gives
   Z((2D)^4) <= Z(D^3 x 2D)^8. (Doubling all four sides gives Phi_2 >= 0.)
2. The hypothesis says Z((2D)^4) >= e^{-S} Z(D^4)^16. With step 1, Z(D^3 x 2D) >= e^{-S/8} Z(D^4)^2.
3. Put p_a = (lambda_a/lambda_0)^D in [0, 1], p_0 = 1, N = sum p_a. Step 2 reads sum p_a^2 >= e^{-S/8} N^2.
   Since p_a <= 1, sum p_a^2 <= N. So N <= e^{S/8}. Each counted level has p_a >= 1/e, and p_0 = 1 is not
   counted. QED

### Corollary B (the spectral form on the family). PROVED by hand from Theorem A and Lemma S

With the data of Theorem A, r_0 = n, D = n L^K: for every K >= K0, the transfer operator of the spatial cube
D^3 at beta_K has at most e (exp(S_0 n^4 / 8) - 1) excited levels with (lambda_a/lambda_0)^D >= 1/e, all
flux sectors, with multiplicity. Also sum_{a>0} (lambda_a/lambda_0)^D <= exp(S_0 n^4/8) - 1, so the full
thermal weight theta(D) is bounded (not small).

Remark on the literal form (11) of row 2282. Row 2282 states (11) for a truncated transfer (every plaquette
factor replaced by a polynomial s_q), on the cube, with r in 8N and an infinite set of cutoffs. ARGUED: its
own inequality (10) (kernel bounds d_q T <= T~ <= T, and d_q^-D -> 1; PROVED there, not checked by me or by
another model) gives sum_a u_a^D <= d_q^-D sum_a (lambda_a/lambda_0)^D. With Corollary B at n a multiple of
8L this gives (11) with C = e (2 exp(S_0 n^4/8) - 1) at all late K. I did not re-derive (10).

### Limits of what is proved (stated so that the next row does not over-read it)

1. The unit is deep in the ultraviolet. At the box level the inverse coupling x_K lies in [y, W'] with
   y >= 2^1600. One-loop guide: the scale where the coupling is of order one is larger than r_0 by a factor
   about exp((3 pi^2/11) x_K). The side r_0 = n >= L n0 >= 2^40 * 4096 release units is not small in release
   units; it is small in physical units by that factor.
2. S is finite and not explicit. W' comes from a compactness argument (step 5), so S_0 and n_* have no
   numerical value. C is |sum of scaleRate| + log 2 + 2E + |C_1| + 6 in the release's constants
   (`GrowthOfTheFreeEnergyProof.lean` L31).
3. S grows like the volume, S_0 n^4, for larger admissible sides n. The entrance needs Phi_2 small at a
   large side. Theorem A says nothing about that.
4. M and delta. Theorem A holds for the pair (M, delta) that (L5) returns when it is given Q = Q_vol and
   NoEscapingAtTables. The release's public theorem also only asserts that some pair (M, delta) exists; it
   gets its pair from the private lemma `fixed_observable_continuum_of_no_escape`
   (`R/Formulation/FixedObservableContinuum.lean` L71-74, L84-87), which takes an arbitrary Q with
   `HoldsAtAdmissibleParameters Q`, calls (L5) with "Q and refined_tables", and returns Q(T, y) with the
   table. The public proof (L160-166) uses Q = NoEscapingAtTables. ARGUED: the same lemma with
   Q = NoEscapingAtTables and Q_vol returns one pair (M, delta) that carries the release's public
   conclusions and, by steps 4-7, the anchor. The lemma is private and I did not compile this variant. So:
   the anchor holds for some admitted data, and (ARGUED) for admitted data that also carry the continuum
   limit; I do not claim it for every pair (M, delta) that satisfies the public statement.
5. The Lean statement of the corollary was not compiled (section 7). Theorem A is a hand proof whose inputs
   are Lean statements that I read; I read one of their proofs.
6. All of this is one model's reading. A different provider should check steps 1, 4, 5 and 6 against the
   quoted Lean lines, and Lemma S, before anything builds on them.

## 5. Tests

- T1, compact U(1), beta -> infinity at fixed physical side. The proof fails at step 5. For U(1) there is no
  running: the level value of the flow equals the bare beta up to bounded terms, so x_K -> infinity with
  beta. The hypothesis of (L7) that keeps x_K bounded is a fixed positive reference response; in the free
  Maxwell theory that response is a function of beta alone, so it cannot stay fixed while beta -> infinity.
  Steps 1-4 and 6 would still give |Phi_2| <= C (1 + log x_K) n'^4, now unbounded, in agreement with the
  count (45/2) log beta of G4. The step that needs four-dimensional non-abelian running is the linear
  descent of the flow (`RunTable.descent`, `lam_pos`) and the stage decay behind (L7). ARGUED: I did not
  build the U(1) flow in the release's terms.
- T2, five-dimensional SU(2). The proof does not apply. The release is written for four dimensions at the
  level of types (`TorusSite n = Fin 4 -> ZMod n`), and its flow statements are those of a marginal
  coupling: steps bounded by 2B, linear descent, one-loop slope (11/(3 pi^2)) log L. In five dimensions the
  dimensionless inverse coupling changes by a factor near L per step. I make no claim that the anchor is
  false in five dimensions on a suitably scaled family; I claim only that this proof gives nothing there.
- T3, agreement with the one-loop growth as the effective coupling at the box goes to zero. The bound of
  step 6 is 16 C (1 + log x) n^4 with x the inverse coupling at the box level. The one-loop count is
  (45/2) log x + 15 log log x. The bound has the same logarithmic form and is larger: its coefficient is
  proportional to the volume in level units, because the lower bound of (L4) pays 6 log x per site (all 12
  link directions) where the count pays 9/2 per site and saves 3/2 on the torus. At the smallest admissible
  side, n about nS x^(1/100), the bound is of order x^(1/25) log x. So the bound is consistent with the
  one-loop growth (an upper bound above it, unbounded as x -> infinity), and it is not sharp. PASS in that
  sense only.

## 6. Kill rule

Not used. The anchor does not reduce to an open item of the existence work when the Lean release is
admitted as a source: it is a corollary of the release's free-energy volume scaling, its root lemma and its
no-escape lemma. On Balaban's printed series alone it reduces to three unprinted parts (section 2.1). On the
record's own route it would wait on rarity (FINISH.md L44; ARGUED, section 2.2).

## 7. Lean record

- No finite computation is a proof step of this note. No Lean 4.36.0 job was needed or run.
- One Lean 4.33.1 job was tried on the Mac mini, in my folder `lean-replay/r2299` (files `Ax.lean`,
  `ax.out`), against the lead's row 1455 build, read-only, with the mini at 69 percent free memory:
  `import ...FromSimilarityCarriesTheInfiniteLatticeProof` followed by `#print axioms
  ...free_energy_volume_growth`, run as `lean -j1 -M 4000`. It FAILED at import, exit 134, output verbatim:
  "libc++abi: terminating due to uncaught exception of type lean::memory_exception: excessive memory
  consumption detected at 'interpreter' (potential solution: increase memory consumption threshold)".
  Maximum resident set 6.0 GB, peak footprint 0.92 GB, 107 s. I did not raise the limit above the process
  appendix's 4000. So the kernel checked nothing for this note. What stands in for it: the file's `.olean`
  from the lead's build, and my source scan for `sorry` and `axiom` (section 2.3).
- A Lean statement of Theorem A would need the same import, so it was not attempted.

## 8. Labels

- PROVED (hand, this note, not checked by another model): Theorem A given (L1)-(L8); Lemma S given the
  transfer facts; Corollary B.
- CITED: (L1)-(L8) (Lean release, lines given; statements read, proofs not read except
  `freeEnergyVolumeScaling_of_bounds`); Balaban's theorems (section 2.1); the transfer operator facts; the
  record's Lemma BND (`library/prior/sa-ym4-lean-trajectory-opus.md` Step 2, ARGUED there, same model family
  as this note, so my re-derivation in step 5 is not an independent check).
- ARGUED: section 2.2; the remark on (11); limit 4; T1 and T2; G4.
- GUIDE: section 3.
- Not done: the October family; a Lean check of Theorem A; reading the proofs of the three inputs of (L1).

RESULT: PROVED by hand (one model, unchecked) that the ultraviolet anchor holds on the Sussman-Alpoge family: for every odd L >= L0 there are M and delta such that for g0 in (0, delta), every integer side n with L | n and n >= n_*, and every late cutoff K, 0 <= Phi_2(n L^K; betaAt(L, M, K, g0)) <= S_0 n^4, with S_0 and n_* finite but not explicit. The proof assembles three compiled theorems of the Sussman-Alpoge Lean release (free_energy_volume_growth; bare_root_with_window_data; NoEscapingLevel through noEscapingTables_of_stageDecay) and adds no new estimate. PROVED by hand also the spectral form: Lemma S turns Phi_2 <= S into sum_a (lambda_a/lambda_0)^D <= e^{S/8}, so at most e(e^{S/8} - 1) slow excited levels on the spatial cube, all flux sectors, at every late cutoff. Tests: T1 fails for U(1) at the upper bound on the unit-scale coupling (step 5); T2 the proof does not apply in five dimensions; T3 the bound is 16C(1 + log x)n^4, above the one-loop (45/2) log x, not sharp. GUIDE (2D exact twin, criteria fixed before the run): G1-G3 PASS. FAILED or not done: the kernel checked nothing here (the axioms print of free_energy_volume_growth hit the 4000 MB limit at import; the source has no sorry and no axiom, and the lead's build holds the compiled file); the October family was not examined; M and delta are those of the root lemma run with this note's Q (the release's own private extraction lemma takes such a Q, so one pair carrying both the continuum limit and the anchor is ARGUED, not compiled). First unproved step after this one: the passage from this side to a side where Phi_2 is small (row 2262's Sigma-2, the entrance); the anchor's unit has inverse coupling at least 2^1600, its S grows like the volume, and nothing here moves in scale.
