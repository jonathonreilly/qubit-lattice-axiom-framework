# Check of library/gap-iaem-carbon.md (Carbon, Gemini)

Checker: Claude Opus 5.5 (this session). The author is a Gemini model, so this
is a cross-provider read. It is not an independent derivation of every step.

Status: COMPLETE.

## Plan

1. Read library/gap-iaem-carbon.md in full.
2. Read the prior run library/gap-step1-carbon.md (section 6) and its check
   library/gap-step1-carbon-check-opus.md (F12, F13).
3. Read lean/gapchain/GapChain/PurIo.lean in full (HasAverageSlope use,
   recordCutoffs, both selection theorems).
4. Check Theorems 1.1-1.3 against those definitions.
5. Check Theorem 2.1, Theorem 2.2, Proposition 2.3.
6. Check Lemma 3.1 and Theorems 3.2-3.4. Read the cited release declarations.
7. Check Proposition 4.1 and Theorems 4.2-4.3.
8. Run the three carbon4/verify_*.py scripts with python3 -I. Classify them.
9. Verdict line.

I did not edit or run Lean. A separate agent owns carbon4/IaemFoundations.lean.

## Sources read

- The note, in full (360 lines).
- gap-step1-carbon.md lines 300-372 (Theorems 6.1-6.3, the (IAEM) statement).
- gap-step1-carbon-check-opus.md F11-F13 and the verdict line.
- PurIo.lean, in full (477 lines).
- Stage0.lean L80-125 (twistedPartition, kappaWeight); Purity.lean L55-75;
  Transfer.lean declaration list (transfer_positive, transfer_compact,
  transfer_hs, transfer_boxSpectrum).
- gap-weak-edge-astra62.md (row 1841) L375-469.
- gap-step1-uniform-astra62.md (row 1830) eq. (1).
- gap-term-read-opus.md (row 1828) item (k3).
- prior/sa-ym4-lean-a1-opus.md, prior/sa-ym4-lean-trajectory-opus.md,
  sa-ym4-lean-trajectory-check-astra62.md, prior/sa-ym4-lean-flow-vs-ca-opus.md
  (grep for the cited names).
- The YM4 Lean release at commit 3932084a9b82fc79466b4a2faad9ec032b637445
  (Sussman and Alpoge, the Mac mini read-only fixture). I read:
  `freeEnergyVolumeScaling` (GrowthOfTheFreeEnergy.lean), `torusPartition`,
  `CouplingsAboveFloor`, `HoldsForAdmissibleParameters` (FreeEnergyDefs.lean),
  `free_energy_volume_growth` (FromSimilarityCarriesTheInfiniteLatticeProof.lean
  L131), `abs_flow_step_le` and `runDomain` (RunAboveTheFloor.lean L38-50,
  L104-113), `run_has_slope` (SlopeOfTheRun.lean L194-199), `tuned_branch_of_le`
  (TunedBranch.lean L7-20), `bare_root_with_window_data` (ReferenceRoots.lean
  L9-25), `HasAverageSlope` and `slopeConst` (FlowOfTheNumbers.lean L10-13),
  `ParameterAssignment.oneLoop` (TheFinerExpansionReturns.lean L28-29),
  `wilsonPartition`, `fineSide`.

## Findings

### F1. Theorem 1.1 (PurIo exports do not give the step pinch)

Lean facts, checked.
- `HasAverageSlope b s c` is `|sum_{Ico i j} b - (j - i) s| <= 2 c` for all
  i <= j (FlowOfTheNumbers.lean L12-13). Note the factor 2.
- `recordCutoffs a s` is `{k | for all i < k, (s/2)(k - i) <= sum_{Ico i k} a}`
  (PurIo.lean L31-32).
- `su2_fixed_observable_cutoffs_at_fixed_offset` calls the head without
  `refined_tables` (PurIo.lean L406-407). Correct as stated.
- In `su2_fixed_observable_selection_on_records` the table T comes from the
  head at L205-206. The floor H is set at L218. So `oneLoop T` is fixed before H.
  Correct as stated.

Sequence arithmetic, rederived.
- a(2t) = 2s, a(2t+1) = 0. Prefix F(n) = (n + (n mod 2)) s. Interval error is
  ((k mod 2) - (i mod 2)) s, in [-s, s]. So `HasAverageSlope a s c` holds with
  2c >= s; c = s works. PROVED.
- At odd k the error is >= 0, so the sum is >= s(k - i) >= (s/2)(k - i). Every
  odd k is a record. PROVED.
- a(2t) = 3s, a(2t+1) = -s. Prefix (n + 2(n mod 2)) s. Error in [-2s, 2s], so
  c = s works. Odd k are records. PROVED.
- With d_x close to a(K_j - q): odd q gives d_x = 2s, even q gives d_x = 0.
  The reference step is 3 d_x/(2 x_0). Since s/x_0 = (2/3)(11/(8 pi^2)) g^2 log L,
  d_x = 2s gives (22/(8 pi^2)) g^2 log L. If the true step is
  (11/(8 pi^2)) g^2 log L, identity (1.2) gives |integral| = (11/(8 pi^2)) g^2 log L,
  which is 4 times the (IAEM) bound. The 8x signed case also checks.

What this proves and what it does not.
- PROVED: the hypotheses that PurIo exports (HasAverageSlope plus record
  membership) do not imply |d_x - b log L| <= (1/8) b log L. Raising H cannot
  supply the pinch, because `oneLoop T` does not depend on H, M, delta or g_0.
  This sharpens F13 of the prior check ("not shown") to "not available by
  raising H".
- NOT PROVED: that (IAEM) is false for the actual system. `oneLoop T t` is a
  definite sequence, `oneLoopCoefficient T.coupling T.rhoA T.lam T.side t`
  (TheFinerExpansionReturns.lean L28-29). The note does not show that it has
  the alternating form. The 4x figure also assumes the true size step equals
  (11/(8 pi^2)) g_eff^2 log L, which is uniform STEP-1 with an exact constant.
  So the "violation" is conditional on two unproved inputs.
- Credit: the alternating sequence is the index shift of the lane's own
  `PurIo.averageSlope_can_miss_infinite_set` (PurIo.lean L62-97, rf10-incr
  section 1). The note does not cite it.
- The repair is trivial and the note itself uses it in Theorem 2.2: x_0, x_1
  are free reference parameters (row 1830 L137). With x_1 := x_0 - b log L the
  pinch is exact.

Verdict 1.1: HOLDS WITH CORRECTION. Correct reading: "PurIo's exports do not
supply the pinch hypothesis of Theorem 6.3". It is not a refutation of (IAEM)
for the release table. Labels: PROVED (non-derivability); conditional (the 4x
and 8x violations).

### F2. Theorem 1.2 (fixed calibration across l)

- Item 1. x_0 = TotalDensityFlow.coupling p beta_K (K - q) does not depend on
  l, because beta_K = betaAt L M K g_0 does not. The window
  [W - 1 + lam q - c_r, W + 2Bq] is from PurIo.lean L311-315 and BND. HOLDS.
- Item 2. The "scheme shift" c_scheme is not defined or bounded anywhere. The
  mismatch formulas (3 b log L c/(2 beta-bar^2), the Sub-regime IIb term) are
  perturbative models. The 10^839 and 10^860 figures are evaluations of these
  models at chosen points. This is ARGUED, not PROVED.
- Item 2 also has an internal tension. Sub-regime I needs beta-bar(l) much
  less than x_0, that is, b log m comparable to x_0. But Theorem 6.3 assumed
  x_0 >= 2 X_m. Row 1830 eq. (1) gives X_m with no explicit form. The note
  does not show that both hold at once. So item 2 is not shown to be a
  counterexample inside the hypotheses of (IAEM).
- Item 3. "X_m >> b log m" is not in row 1830; X_m is not explicit. The
  deconfinement wall it uses (Theorem 6.1(3)) was ARGUED in the prior check
  (F11). ARGUED.
- Theorem 6.3 already restricted (IAEM) to weak l. So items 2-3 restate that
  scope; they do not refute a claim made for other l.

Verdict 1.2: FAILS as a PROVED refutation. Item 1 holds. Items 2-3 are
ARGUED scope remarks (perturbative, with an undefined c_scheme).

### F3. Theorem 1.3 (the 2^48 n_K^2 tail claim)

Read against row 1841 L375-469.
- Row 1841's secant step assumes B >= 2^23 n (B = sqrt(beta)). It then says
  B_- >= 256 n^2 "even at n = 8192". That deduction needs
  (15/16) 2^23 n >= 256 n^2, that is n <= about 30700. At y = 2^48 n_K^2,
  B is about 2^24 n_K. So B >= 2^23 n_K holds, but B_- >= 256 (L n_K)^2 fails
  once n_K is above about 2^16/L^2. Item 1 HOLDS (the route is the n-bound
  inside row 1841's deduction).
- The 1/B coefficient in (27) is [(36300 + 66(270c + 30)) v + 8019] s^4 +
  2924544 s^3 >= 36300 v s^4 = (36300/512) s^5. At B about 2^24 n this is
  about 70.9 * 2^-24 n^4, which grows without bound. Item 2 HOLDS.
- The constant of the loss is 1710 + 40 s + 34 v tau_c s^3. It does not depend
  on beta. So row 1841 cannot make the tail small at large n for any Y.
  Item 3 HOLDS. The attribution of the slack to the J(b) bracket of eq. (3)
  alone is ARGUED; the 40 s term has other sources too.
- Scope: this refutes a remark in Carbon3's "why (IAEM) remains open" list
  (gap-step1-carbon.md L369). It does not refute (IAEM), which is over
  [0, infinity). Row 1841 was written for the fixed pairs s in {1024, 4096};
  its constants were never claimed uniform in n.

Verdict 1.3: HOLDS, as a refutation of Carbon3's tail-control remark, not of
(IAEM).

Summary for Part I: the note's heading "three refutations of (IAEM-l,q) as
stated" is wrong. 1.1 shows a missing hypothesis, 1.2 is ARGUED, 1.3 refutes a
side remark. None proves (IAEM) false for the actual Wilson integrals.

### F4. Theorem 2.1 (deep-UV tail above exp((2 L n_K)^150))

- Leading form, rederived. In log P = log Z(2t) - 2 log Z(t), the Gaussian
  power is beta^(-D/2) with D(2t) - 2 D(t) = 9(2V - 1) - 18(V - 1) = 9, so
  beta^(-9/2). The winding factor beta^-3 log beta enters as +3 log beta -
  log log beta. Total -(3/2) log beta - log log beta. This matches (2.2).
- Step 1: 2^(18M + 130) with M about 3V < s^4/85 is below exp((2s)^7), and
  beta^(-3/2) <= exp(-(3/2)(2s)^150). The twisted ratio bound follows. Arithmetic
  HOLDS given the cited ratio Q^(15/2)/(beta^(3/2) log beta).
- Steps 2-3 use row 1841 constants (L80-82, L90, eqs. (9)-(13), L191) at
  general s >= 1024. Row 1841 stated several of these on its fixed boxes. The
  note does not restate them with their s-dependence, so I could not check the
  extension line by line. The exact constant log(8/C_*) - (9/2) log 1024 needs
  row 1145's normalization, also not restated.
- Item 2 from item 1. (1.9) is right: the divergent single-box parts cancel
  between n and L n, and between x_0 + y and x_1 + y. With (2.2) at both sides,
  the leading terms cancel at equal beta. |H_m(x_1 + Y) - H_m(x_0 + Y)| <=
  3|x_0 - x_1|/Y uses |H_m'| <= 3/x for x >= X_m (row 1830 eq. (1), Y >= X_m).
  HOLDS given (2.2).
- Value: the window [0, exp((2 L n_K)^150)] is far wider than [0, 2^48 n_K^2].
  Nothing in the finite window becomes easier.

Verdict 2.1: NOT CHECKABLE AS WRITTEN for (2.2): the general-s constants are
cited, not restated. (2.3) HOLDS given (2.2). Label: ARGUED.

### F5. Theorem 2.2 and Proposition 2.3 (repaired one-sided IAEM)

- With x_1 := x_0 - b log L, E_run = 0. E_ref = 2 A_m(x_0/2) b log L/x_0 <=
  (1/8) b log L/x_0 = (1/12)(11/(8 pi^2)) g^2 log L. Fractions rechecked.
  1 - 1/12 - 1/4 = 2/3. PROVED.
- Correction (small). (2.5) is a liminf >= -1/4 bound. It gives >= 2/3 - eps,
  not 2/3, unless a slack is used. The term log(log x_0/log x_1) > 0 gives a
  uniform slack because x_0 stays in a bounded window. So 2/3 holds for large j.
- Correction. The hypotheses x_0 >= 2 X_m and A_m(x_0/2) <= 1/16 need H to
  depend on m = l L^q. In PurIo, H is set inside the proof, before l
  (L218, L416). `bare_root_with_window_data` allows any H, so a new selection
  theorem with an (l, q)-dependent floor is possible. Then M, delta and the
  calibration depend on l. That theorem is not written.
- Proposition 2.3, (2.7): by (1.2), the integral equals the size step minus
  the reference step minus 6(S_(Ln) - S_n). With x_1 = x_0 - b log L the
  reference step is (11/(8 pi^2)) g^2 log L up to row 1830's A_m and log-log
  terms. So (IAEM_+*) is uniform STEP-1 with constant 3/4 of the one-loop gain.
  HOLDS. This agrees with F13 of the prior check: the reference-subtracted
  forms restate STEP-1.

Verdict 2.2: HOLDS WITH CORRECTIONS (slack; the (l, q)-dependent floor needs a
new statement). Verdict 2.3: HOLDS. Label: PROVED given row 1830 eq. (1),
row 1827 eq. (3) and Theorem 2.1.

### F6. Lemma 3.1 (trace monotonicity without divisibility)

p_k = lambda_k^(t1)/Z(t1) sums to 1 and p_k^r <= p_k for r >= 1. So
Z(t2)/Z(t1)^(t2/t1) <= 1. This is the monotonicity of l^p norms. Transfer.lean
gives `transfer_positive`, `transfer_compact` and `transfer_hs`, so T^2 is
trace class and t_0 = 2 works.

Verdict 3.1: HOLDS. PROVED (standard).

### F7. Theorem 3.2 (impurity cap without (APR))

Release statements, read at 3932084a9b82.
- `freeEnergyVolumeScaling`: under `HoldsForAdmissibleParameters`, there are
  C >= 0 and nS >= 1 such that, for all beta, t with
  `CouplingsAboveFloor p beta t`, and block sides n <= n' with
  `IsBlockTorusSide p n`, `IsBlockTorusSide p n'` and
  nS flowCoupling(beta, t)^(1/100) <= n:
  |log Z(n') - (n'/n)^4 log Z(n)| <= C (1 + log flowCoupling) n'^4.
  `torusPartition p beta t n` is `wilsonPartition beta (n L^t)`, the cubic
  periodic Wilson integral. `free_energy_volume_growth` discharges it (L131).
  The note's (3.4) is this bound divided by the fine volume. Correct.
- `abs_flow_step_le`: |x_(t+1) - x_t| <= 2 T.B on a run. Exists, as cited.
- BND is not a release declaration. It is the hand Lemma BND of row 1451
  (ARGUED there), checked by row 1453 as "HOLDS AFTER CORRECTION". The note
  lists it among "YM4 Lean release declarations". Correction needed.

The argument, rederived.
- Lemma 3.1 along each axis gives (prod N_mu)^-1 log Z^(0) non-increasing in
  each N_mu >= 2. So the infimum f over boxes is the limit along growing cubes.
  Then f(N_0) <= f + C(1 + log x_t)/L^(4t). Monotonicity from (N_0)^4 to
  (n_K, n_K, n_K, u_K) works because u_K = (l/512) L^K >= 2 L^K = N_0.
- 2 log Z(u) - log Z(2u) <= 2 n^3 u [f + eps] - 2 n^3 u f = (n^4/256) eps. With
  n = l L^(q_0) L^t the L^(4t) cancels. With (1/8) Z^(0) <= Z_+ <= Z^(0) this
  gives J <= M_*(l) as in (3.3). The algebra HOLDS.

Missing hypothesis checks (all fixable, none done in the note).
- (a) `free_energy_volume_growth` holds only for tables in its admissible class:
  T admissible, T.ColdStepHolds, T.rt <= rt_0, y >= y_0(T), `ExpansionHolds`.
  The table in PurIo comes from `bare_root_with_window_data`, which takes a
  predicate Q in the `TotalDensities.HoldsAtAdmissibleParameters` form and
  returns Q T y. One must conjoin the free-energy predicate into Q, as PurIo
  does with `refined_tables`. The two "admissible parameters" wrappers differ
  (FreeEnergyDefs.lean L20-23 versus PairsAtALevel.lean L11-12). A bridge is
  needed and is not shown.
- (b) `IsBlockTorusSide p n` needs L | n and L n_0 <= n. For n = 2 L^(q_0) this
  adds a lower bound on q_0.
- (c) `CouplingsAboveFloor` uses `ClusterExpansionOfAStep.flowCoupling` and the
  floor y_1. The note uses `TotalDensityFlow.coupling`. Agreement above the
  floor is recorded by check 1453 L32. Cite it.
- (d) The release action is exp(-beta * wilsonAction). It must match the
  normalization of beta in Stage0's purity. A per-plaquette additive constant
  cancels in J and in Lemma 3.1. A rescaling of beta would not. Not checked.
- (e) (1/8) Z^(0) <= Z_+ <= Z^(0) is the standard centre Fourier relation for
  the neutral trace with nonnegative twisted integrals. CITED; I did not find
  it as a Lean theorem in this pass.

Verdict 3.2: HOLDS WITH CORRECTIONS. Relabel from "PROVED from cited Lean
declarations" to ARGUED (hand proof from release statements plus the hand
lemma BND), with checks (a)-(e) open. Given (a)-(e), this is a real advance:
a K-free cap on J(l L^K, beta_K) without (APR).

### F8. Theorem 3.3 (bare coupling bracket at stride N)

- Lower and upper bounds on x_K(beta_(K+N)) from descent and N uses of
  `abs_flow_step_le` along the run from beta_(K+N): rederived. With the stride
  (3.5), lam N - (W' - H + c_r) > lam N/2. PROVED given BND.
- The order of beta_K and beta_(K+N) and the bracket follow from
  `tuned_branch_of_le` (TunedBranch.lean L7-11): for b_0 <= b, with
  runFloor <= P and tuning at b_0, (3/4)(b - b_0) <= x_K(b) - x_K(b_0) <=
  (5/4)(b - b_0). It needs only RunTable. `run_has_slope` carries six more
  hypotheses (hK, hT, hS, hL, hR, hA); use `tuned_branch_of_le`. It also needs
  runFloor T y c_r <= P_K, so H must be chosen at least runFloor. H is free in
  `bare_root_with_window_data`.
- The inverse Lipschitz bounds give (2/5) lam N <= Delta beta <=
  (4/3)(2BN + W' - H). Item 1 follows the same way. HOLDS.

Verdict 3.3: HOLDS WITH CORRECTION (cite `tuned_branch_of_le` with the
runFloor <= H condition; BND is a hand lemma). Label: ARGUED from release
statements.

### F9. Theorem 3.4 (single-box PCAE) and the main questions

(1) Identity (3.8): integral of E = log P(n_(K+N), beta_K) - log P(n_(K+N),
beta_(K+N)). Adding the bracket gives the left side. HOLDS; it does not need
beta_K < beta_(K+N).

(2) Pigeonhole: g(m) in [-M_*, 0]; some step has g(m+1) - g(m) >= -M_*/M_blk >
-(1/2) Delta_- kappa. Then the gain is >= (1/2) Delta_- kappa = (1/5) lam N kappa.
Rederived. HOLDS as a conditional implication, given 3.2, 3.3 and (PCAE).
- It gives a gain for the dilation L^N on a syndetic set of cutoffs (one per
  window of M_blk N cutoffs). It is not single-L STEP-1 at every late K.
- `su2_fixed_observable_cutoffs_at_fixed_offset` accepts any infinite A, so
  extraction inside A_step(l) is right. It gives no gap: the gap theorems need
  A inside `passingCutoffs`.

(3) Stride-1 variant: FAILS as stated.
- True per-step bound: kappa_- Delta+ - kappa_+ Delta- =
  kappa_- Delta beta - (kappa_+ - kappa_-) Delta-. With Delta- <= C_Delta this
  gives kappa_- Delta beta - (kappa_+ - kappa_-) C_Delta. The note has
  (kappa_+ - kappa_-) C_Delta/2, which needs Delta- <= C_Delta/2.
- Even with the note's constant, its hypothesis
  (kappa_+ - kappa_-) < (2 b log L/C_Delta) kappa_- gives only a positive mean,
  not (1/2) b log L kappa_-.
- Block averages: BND-2 gives beta_K/(K log L) -> b. That does not give
  (beta_(K*+M) - beta_(K*))/M -> b log L for fixed M as K* grows. A short
  uniform argument is plausible but absent.
- Repair: assume (kappa_+ - kappa_-) C_Delta <= (1/4) b log L kappa_-, prove the
  uniform block slope, and add the drift pigeonhole of Theorem 3.2.

Is (PCAE-l,N) simpler than uniform STEP-1? No. Derivation:
- Write STEP_N(K) := log P(n_(K+N), beta_K) - log P(n_K, beta_K) and
  D(K) := J(n_(K+N), beta_(K+N)) - J(n_K, beta_K) (drift along the calibrated
  trajectory at fixed physical side l). Then (3.8) reads
  STEP_N(K) = I(K) - D(K), with I(K) := integral of E over [beta_K, beta_(K+N)].
- Over strided windows, the sum of D telescopes into [-M_*, M_*] (Theorem 3.2).
- So "I(K) >= c for all late K" gives "STEP_N >= c/2 at one K per window"
  (Theorem 3.4(2)). And "STEP_N(K) >= c for all late K" gives, by the same
  pigeonhole with the opposite sign, "I(K) >= c/2 at one K per window".
- So integrated PCAE and stride-N uniform STEP are inter-reducible. Pointwise
  (PCAE), E >= kappa at every beta in the window, is stronger than the integral
  the proof uses.
- The four-box shape of (IAEM) came only from row 1830's reference subtraction.
  (PCAE) drops that subtraction and returns to the raw quantity. STEP-1 itself
  is already "one box at two couplings plus drift" by (3.8).
- At weak l, kappa is about 3/(2 beta-bar), near 2^-2881. Proving E >= kappa
  needs the beta-derivative of log P on a calibrated box to relative accuracy
  O(1) at that size. That is the same precision problem as (IAEM). The note's
  own section 4.2 lists O1, O2 and (EB) as open.
- Genuine gains: no (APR), no stride-1 sign problem, no reference coupling.

Does Theorem 3.4 work "at any physical scale"?
- The implication (PCAE) => infinite A_step(l) uses Theorems 3.2 and 3.3,
  which have no weak-coupling condition on l. So the reduction is valid for
  every l with 1024 | l. Justified.
- The truth of (PCAE) at crossover or confining l is not shown. The "why"
  paragraph gives RG and glueball estimates. ARGUED.
- The positivity criterion before (3.9) is false as stated. Chebyshev needs
  E_k' to be ordered like p_k, not only E_k' < 0. Counterexample with
  E_0 = 0, E_0' = 0: p = (0.45, 0.45, 0.10), E' = (0, -1, -0.01). Then
  Cov_p(E', p) = -0.2026 - 0.415 * (-0.451) = -0.0154 < 0, so E < 0 although
  every active gap decreases. (Here E_1 = 0; a small E_1 > 0 keeps the sign,
  since Cov is continuous in p.) (The formula E = 2t Cov_p(E', p)/sum p_k^2
  itself rederives correctly.)
- Uniformity of kappa(l) in K is a continuum-limit statement about a
  beta-derivative. The release does not supply it.

Verdict 3.4: (1) HOLDS; (2) HOLDS as a conditional reduction, valid at every l;
(3) FAILS as stated (factor-2 error, insufficient hypothesis, unproved block
slope). (PCAE) is not simpler than uniform STEP-1: in integrated form it is
equivalent to stride-N uniform STEP; the pointwise form is stronger. Labels:
PROVED (implication, given 3.2, 3.3); ARGUED (validity of (PCAE) at any scale).

### F10. Proposition 4.1 (codimension-2 seam)

At a twisted flat field in Stage0's signed-plaquette form, the flipped
plaquette has (1/2) tr = -1, so W(boundary p_*) = -I. Two paths around p_*
differ by -I and average to zero. HOLDS (elementary).

Correction to framing. Row 1828 (k3) argued in the centre-cut picture: a
codimension-1 layer, crossed an even number of times by a closed contractible
loop. That reasoning is right in that picture. Proposition 4.1 shows only that
Stage0's signed-plaquette picture is the wrong one for contour averages.
Theorem 4.2 is row 1828's argument made rigorous on the cover. So "corrects a
topological error in row 1828" overstates it.

Verdict 4.1: HOLDS (framing corrected). PROVED.

### F11. Theorem 4.2 (twist equivariance on the quasi-periodic cover)

- (1): a (mu, nu) plaquette at x_mu = s - 1 has two mu-links, both at
  x_mu = s - 1, so both flip. Plaquettes without mu are untouched. HOLDS.
- (2): for a contour of lifted extent < s/2, the parity of seam crossings is
  set by its endpoints. For a coarse bond (y, mu) this is odd only when mu is
  in z and y_mu = s - L. All contours get the same central sign, so the mean
  and its norm transform as stated. HOLDS under the stated hypotheses.
- (3): Fubini with a normalized, positive kernel, plus Carbon2 Lemma 2.1
  (checked in gap-crux-carbon2-check-opus.md). HOLDS.
- Correction. The hypotheses on the kernel (contour extent < s/2, base sets and
  hot lumps from plaquette traces only, normalization depending only on the
  norm of the mean) are taken from row 1456's reading of LumpsOnATorus.lean. I
  did not check them against the Lean source. Lean defines the kernel on tori.
  The cover kernel is a new object with the same local formula. That port is
  the note's own obligation O1.

Verdict 4.2: HOLDS WITH CORRECTION (conditional on the kernel hypotheses; the
cover kernel is not the Lean object). Label: PROVED given those hypotheses.

### F12. Theorem 4.3 (flat locus, splitting)

- (1) FAILS as written. On a torus, the cyclic l-infinity diameter of any
  vertex set is at most floor(N/2) < N. So "diam < min(m, tau)" does not keep y
  inside a non-wrapping box. Counterexample: the centred Polyakov loop
  Re tr P - Re tr P(1) along one axis. Its links have cyclic diameter
  floor(N/2) < N. It does not vanish on a flat field with nontrivial holonomy.
  Repair: assume y lies in a box with b_mu - a_mu < N_mu, with no full cycle
  in any direction (lifted extent). Then the gauge-trivialization proof
  HOLDS.
- (2) is algebra: Z_+ = D^(0)(1) I^+. HOLDS. Index error: with
  t_* = K + N - q, the coarse side is n_(K+N)/L^(t_*) = l L^q, not
  L^N l L^q. Fix m or t_*.
- The lower bound E_fluc >= (9/32) g_eff^2 in the diagnosis is conditional on
  O1 and O2. Arithmetic (3/4)(3/(2x)) = (9/32)(4/x) checks.

Verdict 4.3: HOLDS WITH CORRECTIONS (hypothesis of (1); index in (2)).

### F13. Scripts (run from copies in a scratch directory)

I copied the three scripts and the current IaemFoundations.lean into a scratch
directory. I ran each with python3 -I by absolute path, from outside carbon4.
This kept the clone unchanged (each script writes its JSON next to itself).

- verify_part1_iaem_refutation.py: rc = 0. Output JSON identical to the
  committed part1_refutation_results.json. It checks the sequence arithmetic
  for 1.1 (exact Fractions, n, k < 60), the 4x and 8x ratios from hard-coded
  coefficients (11/8 versus 11/32), Decimal evaluations of the model formulas
  of 1.2, and integer arithmetic of row 1841's constants for 1.3. Load-bearing:
  only the record and slope arithmetic of 1.1. The rest is arithmetic on
  assumed inputs.
- verify_part2_3_4_replacements.py: rc = 0. Output identical to
  part2_3_4_results.json. It checks the quaternion identity
  1 - Re[g, h] = 2|Im g x Im h|^2 on 36 pairs (an exact algebraic identity),
  the margins 7/32, 1/12, 2/3, Lemma 3.1 on 18 finite spectra, one stride
  example, a 2D seam example, contour signs on one configuration of
  (Z/6)^3 x Z, and three contractible loops on one flat field. It does not
  test Theorem 2.1's estimates, Theorem 3.2, Theorem 3.4's reduction, or the
  Lean kernel. The plaquette test fixes x_0 = x_3 = 0, so it never meets the
  z_3 seam. Not load-bearing.
- verify_lean_mirror.py: rc = 0. Output identical except line_count 406
  (committed: 397); the other agent is editing IaemFoundations.lean. It is a
  text audit plus a Python mirror of the decide arithmetic. It is not a Lean
  check. The Lean file holds Int/Nat skeletons, not the real-valued theorems.
- Floats: `float` appears only in output formatting and in
  math.ceil(float(...)) for one stride example. No float is a proof step.

### Summary table

| Claim | Verdict | Label |
|---|---|---|
| 1.1 PurIo exports and the pinch | HOLDS WITH CORRECTION: exports do not give the pinch; no refutation of (IAEM) for the release table | PROVED (non-derivability); conditional (4x, 8x) |
| 1.2 fixed calibration | FAILS as a proved refutation; item 1 holds | ARGUED (items 2-3) |
| 1.3 2^48 n_K^2 tail | HOLDS, against Carbon3's remark, not (IAEM) | PROVED |
| 2.1 tail above exp((2 L n_K)^150) | NOT CHECKABLE AS WRITTEN for (2.2); (2.3) holds given (2.2) | ARGUED |
| 2.2 repaired one-sided IAEM | HOLDS WITH CORRECTIONS (slack; floor depends on l, q) | PROVED given inputs |
| 2.3 equivalence to STEP-1 | HOLDS | PROVED |
| 3.1 trace monotonicity | HOLDS | PROVED |
| 3.2 impurity cap without (APR) | HOLDS WITH CORRECTIONS (BND is hand; table class, side, flow, beta-normalization, Z_+ bracket checks open) | ARGUED |
| 3.3 stride-N bracket | HOLDS WITH CORRECTION (use tuned_branch_of_le; H >= runFloor) | ARGUED |
| 3.4 (1)-(2) PCAE reduction | HOLDS as a conditional reduction at every l; not simpler than STEP | PROVED given 3.2, 3.3 |
| 3.4 (3) stride-1 variant | FAILS as stated (constant, hypothesis, block slope) | - |
| PCAE positivity criterion | FAILS (Chebyshev needs ordering; counterexample) | - |
| PCAE at crossover/confining l | not shown | ARGUED |
| 4.1 seam frustration | HOLDS (framing corrected) | PROVED |
| 4.2 twist equivariance on cover | HOLDS WITH CORRECTION (kernel hypotheses; cover kernel is new) | PROVED given hypotheses |
| 4.3 flat locus, splitting | HOLDS WITH CORRECTIONS ((1) hypothesis; (2) index) | PROVED after repair |

Uniform STEP-1 and (PUR-io) stay OPEN. The note moves one input: the (APR)
cap, if F7 (a)-(e) are closed.

VERDICT: HOLDS WITH CORRECTIONS - what survives is the APR-free impurity cap (Theorem 3.2, as an ARGUED hand proof from release statements with five hypothesis checks open), Lemma 3.1, the stride-N coupling bracket, the scale-free conditional reduction 3.4(1)-(2) (equivalent in integrated form to stride-N uniform STEP, not simpler), the non-derivability of the pinch from PurIo's exports, the row 1841 tail refutation and the repaired twist and flat-locus facts, while no claim refutes (IAEM) for the actual system, Theorems 1.2 and 2.1 are ARGUED, 3.4(3) and the PCAE positivity criterion fail as stated, and uniform STEP-1 and (PUR-io) stay open.
